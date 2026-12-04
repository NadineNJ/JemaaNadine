pipeline {
    agent any

    tools {
        maven 'Maven3'
        jdk 'JDK17'
    }

    environment {
        DOCKER_IMAGE = 'nadinej/backend-app'
        DOCKER_TAG = 'latest'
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
                    bat 'mvn clean compile -Dmaven.repo.local=C:\\Users\\jemaa\\.m2\\repository'
                }
            }
        }

        stage('Tests') {
            steps {
                dir('backend/backend') {
                    bat 'mvn test -Dmaven.repo.local=C:\\Users\\jemaa\\.m2\\repository'
                }
            }
        }

        stage('SonarQube') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    dir('backend/backend') {
                        bat 'mvn sonar:sonar -Dsonar.projectKey=JemaaNadine -Dsonar.projectName=JemaaNadine -Dsonar.host.url=http://localhost:9000 -Dsonar.token=sqp_d39d8722adb6e8839531a4e0c160822074cc394f -Dsonar.scanner.skipJreProvisioning=true -Dsonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml -Dmaven.repo.local=C:\\Users\\jemaa\\.m2\\repository'
                    }
                }
            }
        }

        stage('Package') {
            steps {
                dir('backend/backend') {
                    bat 'mvn package -DskipTests -Dmaven.repo.local=C:\\Users\\jemaa\\.m2\\repository'
                }
            }
        }

        stage('Docker Build') {
            steps {
                dir('backend/backend') {
                    bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" build -t nadinej/backend-app:latest .'
                }
            }
        }

        stage('Docker Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" login -u %DOCKER_USER% -p %DOCKER_PASS%'
                    bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" push nadinej/backend-app:latest'
                }
            }
        }

        stage('Deploy MySQL') {
            steps {
                bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" rm -f mysql || exit 0'
                bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" run -d --name mysql -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=test_db -p 3306:3306 mysql:8.0'
            }
        }

        stage('Deploy Backend') {
            steps {
                bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" rm -f backend-app || exit 0'
                bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" pull nadinej/backend-app:latest'
                bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" run -d --name backend-app -p 8081:8080 --link mysql:mysql -e SPRING_DATASOURCE_URL=jdbc:mysql://mysql:3306/test_db -e SPRING_DATASOURCE_USERNAME=root -e SPRING_DATASOURCE_PASSWORD=root nadinej/backend-app:latest'
            }
        }

        stage('Verify') {
            steps {
                bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" ps'
                sleep(time: 10, unit: 'SECONDS')
                bat '"C:\\\\Users\\\\jemaa\\\\AppData\\\\Local\\\\Programs\\\\DockerDesktop\\\\resources\\\\bin\\\\docker.exe" logs backend-app'
            }
        }
    }
}