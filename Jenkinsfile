pipeline {
    agent any

    stages {

        stage('Build') {
            steps {
                echo 'Starting Build Stage'

                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                echo 'Starting Test Stage'

                bat 'python -m pytest -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Starting Deployment Stage'

                echo 'Application is ready for deployment!'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline Completed Successfully!'
        }

        failure {
            echo 'CI/CD Pipeline Failed!'
        }
    }
}