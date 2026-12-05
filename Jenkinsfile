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
                withSonarQubeEnv('SonarQube') {
                    script {
                        // SonarQube 26 refuses webhooks that resolve to private or
                        // loopback addresses, so wait for the Compute Engine task
                        // through the Web API. Once it is finished, the first
                        // waitForQualityGate check returns the gate without a webhook.
                        def report = readFile('backend/target/sonar/report-task.txt')
                        def taskId = (report =~ /ceTaskId=(\S+)/)[0][1]

                        timeout(time: 5, unit: 'MINUTES') {
                            def taskStatus = 'IN_PROGRESS'
                            while (taskStatus == 'IN_PROGRESS' || taskStatus == 'PENDING') {
                                def raw = bat(returnStdout: true, script: "curl -s -f -H \"Authorization: Bearer %SONAR_AUTH_TOKEN%\" \"%SONAR_HOST_URL%/api/ce/task?id=${taskId}\"").trim()
                                taskStatus = sonarTaskStatus(raw)
                                if (taskStatus == null) {
                                    error "Unexpected SonarQube Compute Engine response: ${raw}"
                                }
                                if (taskStatus == 'IN_PROGRESS' || taskStatus == 'PENDING') {
                                    sleep time: 5, unit: 'SECONDS'
                                }
                            }
                            if (taskStatus != 'SUCCESS') {
                                error "SonarQube analysis failed with status ${taskStatus}"
                            }
                        }
                        waitForQualityGate abortPipeline: true
                    }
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

// Matching must stay outside the CPS-transformed pipeline body: a
// java.util.regex.Matcher is not serializable and breaks the program at sleep.
@NonCPS
def sonarTaskStatus(String response) {
    def m = response =~ /"task"\s*:\s*\{[^}]*?"status"\s*:\s*"([A-Z_]+)"/
    return m.find() ? m.group(1) : null
}
