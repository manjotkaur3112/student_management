CREATE DATABASE IF NOT EXISTS student_management_system;
USE student_management_system;

CREATE TABLE users(
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin','student') NOT NULL
);

CREATE TABLE students(
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20) UNIQUE NOT NULL,
    name VARCHAR(100),
    dob DATE,
    gender VARCHAR(10),
    branch VARCHAR(10),
    phone VARCHAR(15),
    cgpa DECIMAL(3,2) DEFAULT 0.00
);

CREATE TABLE marks(
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id VARCHAR(20),
    subject VARCHAR(100),
    marks INT,
    grade VARCHAR(2),
    FOREIGN KEY(student_id) REFERENCES students(student_id) ON DELETE CASCADE
);