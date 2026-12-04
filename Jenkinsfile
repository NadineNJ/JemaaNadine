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

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build, Test & Coverage') {
            steps {
                dir('backend') {
                    // Runs the JUnit tests and generates the JaCoCo report
                    // required by SonarQube (target/site/jacoco/jacoco.xml).
                    bat 'mvn -B clean verify'
                }
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    dir('backend') {
                        // The project key (JemaaNadine) and the exclusions are
                        // declared in backend/pom.xml.
                        bat 'mvn -B org.sonarsource.scanner.maven:sonar-maven-plugin:sonar'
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

        stage('Docker Build') {
            steps {
                dir('backend') {
                    bat 'docker build -t nadinej/backend-app:%BUILD_NUMBER% -t nadinej/backend-app:latest .'
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'backend/target/surefire-reports/*.xml'
        }
        failure {
            echo 'Backend pipeline failed - check the Quality Gate and the test report.'
        }
    }
}
