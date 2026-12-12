# Use Java 21 runtime environment
FROM eclipse-temurin:21-jre

# Set working directory
WORKDIR /app

# Copy pre-built JAR from Maven target directory
COPY target/backend-1.0.0.jar app.jar

# Expose Spring Boot default port
EXPOSE 8080

# Run the application
ENTRYPOINT ["java", "-jar", "app.jar"]