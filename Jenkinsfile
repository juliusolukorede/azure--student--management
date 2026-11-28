pipeline {
    agent any

    environment {
        IMAGE_NAME = 'student-management'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            steps {
                sh '''
                    docker run --rm \
                      -v "$WORKSPACE:/workspace" \
                      -w /workspace \
                      python:3.12-slim \
                      sh -c 'pip install --no-cache-dir -r requirements.txt && python -m unittest discover -s tests -v'
                '''
            }
        }

        stage('Build image') {
            steps {
                sh 'docker build --tag "$IMAGE_NAME:$BUILD_NUMBER" .'
            }
        }

        stage('Container smoke test') {
            steps {
                sh '''
                    docker run --rm "$IMAGE_NAME:$BUILD_NUMBER" \
                      python -c "from src.app import create_app; response = create_app().test_client().get('/'); assert response.status_code == 200, response.status_code"
                '''
            }
        }
    }
}
