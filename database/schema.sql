
CREATE DATABASE IF NOT EXISTS student_performance_db;

USE student_performance_db;

CREATE TABLE IF NOT EXISTS students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department VARCHAR(100) NOT NULL,
    year_of_study INT NOT NULL,
    cgpa DECIMAL(3,2)
);

CREATE TABLE IF NOT EXISTS academic_performance (
    performance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    marks_obtained DECIMAL(5,2) NOT NULL,
    max_marks DECIMAL(5,2) DEFAULT 100,
    semester INT NOT NULL,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
);

CREATE TABLE IF NOT EXISTS attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    total_classes INT NOT NULL,
    attended_classes INT NOT NULL,
    semester INT NOT NULL,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
);

CREATE TABLE IF NOT EXISTS technical_skills (
    skill_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    skill_name VARCHAR(100) NOT NULL,
    skill_score DECIMAL(5,2) NOT NULL,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
);
