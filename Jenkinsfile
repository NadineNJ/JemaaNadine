pipeline {
    agent any

    tools {
        maven 'Maven3'
        jdk 'JDK17'
    }

    stages {
        stage('Checkout Git') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/NadineNJ/JemaaNadine.git'
            }
        }

        stage('Build') {
            steps {
                dir('backend/backend') {
                    bat 'mvn clean compile'
                }
            }
        }

        stage('Tests') {
            steps {
                dir('backend/backend') {
                    bat 'mvn test -Dspring.autoconfigure.exclude=org.springframework.boot.autoconfigure.jdbc.DataSourceAutoConfiguration'
                }
            }
        }

        stage('SonarQube') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    dir('backend/backend') {
                        bat 'mvn sonar:sonar -Dsonar.projectKey=JemaaNadine -Dsonar.projectName=JemaaNadine -Dsonar.host.url=http://host.docker.internal:9000'
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 2, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
            }
        }

        stage('Package') {
            steps {
                dir('backend/backend') {
                    bat 'mvn package -DskipTests'
                }
            }
        }
    }
}
