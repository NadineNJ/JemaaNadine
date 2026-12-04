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
        SONAR_HOST_URL    = 'http://localhost:9000'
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
                        bat 'mvn sonar:sonar -B ' +
                           '-Dsonar.projectKey=%SONAR_PROJECT_KEY% ' +
                           '-Dsonar.projectName=JemaaNadine ' +
                           '-Dsonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml'
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                script {
                    // Wait for SonarQube to finish processing, then check result
                    echo "Waiting for SonarQube to process analysis..."
                    sleep(time: 15, unit: 'SECONDS')
                    
                    // Use waitForQualityGate with immediate timeout to get current status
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

        stage('Docker Build') {
            steps {
                dir('backend/backend') {
                    bat '"C:/Users/jemaa/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" build -t %DOCKER_IMAGE%:%DOCKER_TAG% .'
                }
            }
        }

        stage('Docker Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    bat '"C:/Users/jemaa/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" login -u %DOCKER_USER% -p %DOCKER_PASS%'
                    bat '"C:/Users/jemaa/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" push %DOCKER_IMAGE%:%DOCKER_TAG%'
                }
            }
        }

        stage('Deploy to Kubernetes') {
            environment {
                KUBECONFIG = 'C:/k8s-tools/kubeconfig'
            }
            steps {
                dir('k8s') {
                    bat 'C:/k8s-tools/kubectl.exe apply -f mysql-deployment.yaml'
                    bat 'C:/k8s-tools/kubectl.exe rollout status deployment/mysql --timeout=300s'
                    bat 'C:/k8s-tools/kind.exe load docker-image %DOCKER_IMAGE%:%DOCKER_TAG% --name jemaadine'
                    bat 'C:/k8s-tools/kubectl.exe apply -f backend-deployment.yaml'
                    bat 'C:/k8s-tools/kubectl.exe rollout status deployment/backend-app --timeout=300s'
                }
            }
        }

    }
}
