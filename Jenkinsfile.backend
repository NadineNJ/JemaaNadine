pipeline {
    agent any

    tools {
        maven 'Maven3'
        jdk 'JDK21'
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        DOCKER_IMAGE = 'nadinej/backend-app'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build, Test & Coverage') {
            steps {
                dir('backend') {
                    // Compiles, runs JUnit tests and generates JaCoCo XML coverage report
                    // at target/site/jacoco/jacoco.xml (required by SonarQube).
                    bat 'mvn -B clean verify'
                }
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    dir('backend') {
                        // The token and the server URL come from the Jenkins SonarQube
                        // server configuration: never hard-code them in the repository.
                        bat 'mvn -B org.sonarsource.scanner.maven:sonar-maven-plugin:sonar -Dsonar.host.url=%SONAR_HOST_URL% -Dsonar.token=%SONAR_AUTH_TOKEN%'
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 5, unit: 'MINUTES') {
                    // Waits for SonarQube to finish processing and checks the gate.
                    // Requires a webhook configured in SonarQube pointing to Jenkins.
                    waitForQualityGate abortPipeline: true
                }
            }
        }

        stage('Docker Build & Push') {
            steps {
                dir('backend') {
                    bat 'docker build -t %DOCKER_IMAGE%:%BUILD_NUMBER% -t %DOCKER_IMAGE%:latest .'
                    withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USR', passwordVariable: 'DOCKER_PSW')]) {
                        bat 'docker login -u %DOCKER_USR% -p %DOCKER_PSW%'
                        bat 'docker push %DOCKER_IMAGE%:%BUILD_NUMBER%'
                        bat 'docker push %DOCKER_IMAGE%:latest'
                    }
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'backend/target/surefire-reports/*.xml'
        }
        success {
            echo 'Backend pipeline passed. Image pushed to Docker Hub.'
        }
        failure {
            echo 'Backend pipeline FAILED — check the Quality Gate result and the test report.'
        }
    }
}
