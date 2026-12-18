CREATE DATABASE IF NOT EXISTS app_db;
USE app_db;

CREATE TABLE IF NOT EXISTS user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

INSERT INTO user (name) VALUES ('Nguyen Minh Chien'), ('Tran Thi Binh'), ('Le Minh Chau');