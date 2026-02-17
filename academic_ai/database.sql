CREATE DATABASE academic_ai;

USE academic_ai;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    math INT,
    physics INT,
    chemistry INT,
    weak_subject VARCHAR(50)
);
