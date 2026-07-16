CREATE DATABASE IF NOT EXISTS mydb;
USE mydb;

CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    department VARCHAR(50) NOT NULL
);

DELETE FROM employees;

INSERT INTO employees (name, salary, department) VALUES
('Aksh', 45000, 'CSE'),
('Priya', 52000, 'ECE'),
('Ravi', 38000, 'EEE'),
('Meera', 61000, 'CSE'),
('Karan', 49500, 'ECE'),
('Divya', 55000, 'EEE');

SELECT * FROM employees;