pipeline {
    agent any

    stages {

        stage('Clone') {
            steps {
                git 'https://github.com/manishvenki/Student_API'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t student-dashboard .'
            }
        }

        stage('Run Container') {
            steps {
                bat 'docker stop student-dashboard || exit 0'
                bat 'docker rm student-dashboard || exit 0'
                bat 'docker run -d -p 5000:5000 --name student-dashboard student-dashboard'
            }
        }
    }
}