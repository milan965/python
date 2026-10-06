CREATE DATABASE flask_student_management;

USE flask_student_management;

CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    course VARCHAR(100) NOT NULL
);

INSERT INTO students (name, email, course)
VALUES
('Rahul', 'rahul@gmail.com', 'Python'),
('Amit', 'amit@gmail.com', 'Flask'),
('Priya', 'priya@gmail.com', 'PHP'),
('Neha', 'neha@gmail.com', 'JavaScript');

ALTER TABLE students
ADD COLUMN gender VARCHAR(20),
ADD COLUMN hobby VARCHAR(255),
ADD COLUMN city VARCHAR(100),
ADD COLUMN image VARCHAR(255);

