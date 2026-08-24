pipeline {
    agent any

    environment {
        SONARQUBE = 'sonarqube'
        SCANNER = 'SonarScanner'
        SONAR_PROJECT_KEY = 'hello-python'

        // Jenkins credential ID
        SONAR_API_TOKEN = credentials('sonar-token')

        // Current Jenkins VM
        SONAR_HOST_URL = 'http://34.14.129.146:9000'

        // Current App VM
        APP_VM = '34.47.176.191'
        APP_USER = 'nirja925'
    }

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/nirja07/hello-python.git'
            }
        }

        stage('Build') {
            steps {
                sh '''
                    echo "Building application..."
                    python3 -m pip install --user -r requirements.txt
                    echo "Build completed."
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    echo "Running tests..."
                    python3 -m pytest -q
                '''
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv("${SONARQUBE}") {
                    withEnv(["PATH+SONAR=${tool SCANNER}/bin"]) {
                        sh '''
                            echo "Running SonarQube analysis..."

                            sonar-scanner \
                              -Dsonar.projectKey=$SONAR_PROJECT_KEY \
                              -Dsonar.sources=. \
                              -Dsonar.host.url=$SONAR_HOST_URL \
                              -Dsonar.token=$SONAR_API_TOKEN

                            echo "SonarQube analysis completed."
                        '''
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 5, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
            }
        }

        stage('Deploy to App VM') {
            steps {
                sshagent(credentials: ['gce-ssh']) {
                    sh '''
                        echo "Deploying application to App VM..."

                        ssh -o StrictHostKeyChecking=no \
                            ${APP_USER}@${APP_VM} \
                            "mkdir -p /home/${APP_USER}/app"

                        scp -o StrictHostKeyChecking=no -r \
                            app.py requirements.txt \
                            ${APP_USER}@${APP_VM}:/home/${APP_USER}/app/

                        echo "Files copied successfully."

                        ssh -o StrictHostKeyChecking=no \
                            ${APP_USER}@${APP_VM} \
                            "sudo systemctl daemon-reload && \
                             sudo systemctl restart flaskapp && \
                             sudo systemctl enable flaskapp"

                        echo "Deployment completed."
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline Succeeded'
        }

        failure {
            echo 'Pipeline Failed'
        }
    }
}
