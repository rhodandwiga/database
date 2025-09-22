-- database_schema.sql

-- Create the database
CREATE DATABASE IF NOT EXISTS school_db;

-- Switch to the database
USE school_db;

-- Drop existing tables (to avoid errors when re-importing)
DROP TABLE IF EXISTS enrollments;
DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS courses;

-- =========================
-- Table: Students
-- =========================
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);

-- =========================
-- Table: Courses
-- =========================
CREATE TABLE courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description VARCHAR(250)
);

-- =========================
-- Table: Enrollments
-- (Many-to-Many between Students & Courses)
-- =========================
CREATE TABLE enrollments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    UNIQUE (student_id, course_id)
);

-- =========================
-- Sample Data
-- =========================

-- Insert Students
INSERT INTO students (name, email) VALUES
('Alice Johnson', 'alice@example.com'),
('Bob Smith', 'bob@example.com'),
('Charlie Brown', 'charlie@example.com');

-- Insert Courses
INSERT INTO courses (title, description) VALUES
('Database Systems', 'Learn relational databases and SQL'),
('Web Development', 'Build websites with HTML, CSS, JS, and frameworks'),
('Machine Learning', 'Introduction to ML concepts and algorithms');

-- Insert Enrollments
INSERT INTO enrollments (student_id, course_id) VALUES
(1, 1),  -- Alice in Database Systems
(1, 2),  -- Alice in Web Development
(2, 1),  -- Bob in Database Systems
(3, 3);  -- Charlie in Machine Learning
