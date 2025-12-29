#Pull offcial Mysql image
FROM mysql:8.0

#Set environment variables for Mysql

ENV MYSQL_ROOT_PASSWORD=rootpassword
ENV MYSQL_DATABASE=mydatabase

#Copy the initialization script to the container
COPY init.sql /docker-entrypoint-initdb.d/

#Expose the default Mysql port
EXPOSE 3307



#docker commands for record purposes
#docker build -t mysql_image MySQL/.
#docker network create hk_network
#docker run -d --name mysql_container --network hk_network -p 3307:3306 mysql_image
#docker stop mysql_container
#docker start mysql_container
#docker logs mysql_container
#docker exec -it mysql_container mysql -u root -p

# then at the mysql> prompt:
#SHOW DATABASES;
#USE mydatabase;
#SHOW TABLES;
#SELECT DATABASE();
#SHOW CREATE TABLE users;
#SELECT COUNT(*) FROM users;
#SELECT * FROM users LIMIT 100;