FROM openjdk:latest
EXPOSE 8080
RUN mkdir /opt/application

COPY ./target/manager-1.3.0-SNAPSHOT.jar /opt/application

CMD ["java","-jar","/opt/application/manager-1.3.0-SNAPSHOT.jar"]
