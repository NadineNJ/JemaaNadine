pipeline {
    agent any

    tools {
        maven 'Maven3'
        jdk 'JDK17'
    }

    environment {
        DOCKER_IMAGE     = 'nadinej/backend-app'
        DOCKER_TAG       = 'latest'
        SONAR_PROJECT_KEY = 'JemaaNadine'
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
                    sh 'mvn clean compile -B'
                }
            }
        }

        stage('Tests') {
            steps {
                dir('backend/backend') {
                    sh 'mvn test -B'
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
                        sh 'mvn sonar:sonar -B ' +
                           '-Dsonar.projectKey=${SONAR_PROJECT_KEY} ' +
                           '-Dsonar.projectName=JemaaNadine ' +
                           '-Dsonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml'
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 10, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
            }
        }

        stage('Package') {
            steps {
                dir('backend/backend') {
                    sh 'mvn package -DskipTests -B'
                }
            }
        }

        stage('Docker Build') {
            steps {
                dir('backend/backend') {
                    sh 'docker build -t ${DOCKER_IMAGE}:${DOCKER_TAG} .'
                }
            }
        }

        stage('Docker Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    sh 'echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin'
                    sh 'docker push ${DOCKER_IMAGE}:${DOCKER_TAG}'
                }
            }
        }

        // ── Docker direct-deploy stages: DISABLED, replaced by Kubernetes ─────
        // stage('Deploy MySQL (Docker)') {
        //     steps {
        //         sh 'docker rm -f mysql || true'
        //         sh 'docker run -d --name mysql -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=test_db -p 3306:3306 mysql:8.0'
        //     }
        // }
        // stage('Deploy Backend (Docker)') {
        //     steps {
        //         sh 'docker rm -f backend-app || true'
        //         sh 'docker pull nadinej/backend-app:latest'
        //         sh 'docker run -d --name backend-app -p 8081:8080 --link mysql:mysql nadinej/backend-app:latest'
        //     }
        // }
        // ─────────────────────────────────────────────────────────────────────

        stage('Deploy to Kubernetes') {
            steps {
                dir('k8s') {
                    sh 'kubectl apply -f mysql-deployment.yaml'
                    sh 'kubectl apply -f backend-deployment.yaml'
                    sh 'kubectl rollout status deployment/backend-app --timeout=120s'
                }
            }
        }

    }
}
