pipeline {
    agent any

    tools {
        maven 'Maven3'
        jdk 'JDK17'
    }

    environment {
        DOCKER_IMAGE      = 'nadinej/backend-app'
        DOCKER_TAG        = 'latest'
        SONAR_PROJECT_KEY = 'JemaaNadine'
        SONAR_HOST_URL    = 'http://192.168.1.17:9000'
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
                    bat 'mvn clean compile -B'
                }
            }
        }

        stage('Tests') {
            steps {
                dir('backend/backend') {
                    bat 'mvn test -B'
                }
            }
            post {
                always {
                    junit allowEmptyResults: true,
                          testResults: 'backend/backend/target/surefire-reports/*.xml'
                }
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    dir('backend/backend') {
                        bat 'mvn verify sonar:sonar -B ' +
                           '-Dsonar.projectKey=%SONAR_PROJECT_KEY% ' +
                           '-Dsonar.projectName=JemaaNadine ' +
                           '-Dsonar.host.url=%SONAR_HOST_URL% ' +
                           '-Dsonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml'
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                script {
                    echo "Waiting for SonarQube to process analysis..."
                    sleep(time: 15, unit: 'SECONDS')
                    timeout(time: 1, unit: 'MINUTES') {
                        def qg = waitForQualityGate()
                        if (qg.status != 'OK') {
                            unstable("Quality Gate failed: ${qg.status}")
                            echo "WARNING: Quality Gate status is ${qg.status}"
                            echo "Check SonarQube dashboard: ${env.SONAR_HOST_URL}/dashboard?id=${env.SONAR_PROJECT_KEY}"
                        } else {
                            echo "Quality Gate passed!"
                        }
                    }
                }
            }
        }

        stage('Package') {
            steps {
                dir('backend/backend') {
                    bat 'mvn package -DskipTests -B'
                }
            }
        }

        // ── Docker stages: DISABLED (Docker not installed on Jenkins Windows) ──
        // stage('Docker Build') {
        //     steps {
        //         dir('backend/backend') {
        //             bat 'docker build -t %DOCKER_IMAGE%:%DOCKER_TAG% .'
        //         }
        //     }
        // }
        // stage('Docker Push') {
        //     steps {
        //         withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
        //                 usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
        //             bat 'docker login -u %DOCKER_USER% -p %DOCKER_PASS%'
        //             bat 'docker push %DOCKER_IMAGE%:%DOCKER_TAG%'
        //         }
        //     }
        // }
        // ───────────────────────────────────────────────────────────────────

        // ── Kubernetes: DISABLED (kubectl not installed on Jenkins Windows) ──
        // stage('Deploy to Kubernetes') {
        //     steps {
        //         dir('k8s') {
        //             bat 'kubectl apply -f mysql-deployment.yaml'
        //             bat 'kubectl apply -f backend-deployment.yaml'
        //             bat 'kubectl rollout status deployment/backend-app --timeout=120s'
        //         }
        //     }
        // }
        // ───────────────────────────────────────────────────────────────────

    }
}
