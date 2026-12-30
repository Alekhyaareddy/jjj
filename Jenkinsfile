
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\Alekhya\\AppData\\Local\\Programs\\Python\\Python311\\python.exe'
    }

    stages {

        stage('Build') {
            steps {
                echo 'Starting Build Stage'

                bat '"%PYTHON%" --version'

                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                echo 'Starting Test Stage'

                bat '"%PYTHON%" -m pytest -v test_app.py'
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
