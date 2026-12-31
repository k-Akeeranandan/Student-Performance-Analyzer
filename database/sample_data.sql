
USE student_performance_db;

-- 1. Student Details
INSERT INTO students
(student_id, full_name, email, department, year_of_study, cgpa)
VALUES
(1, 'Arjun Kumar', 'arjun@gmail.com', 'AI & DS', 3, 9.20),
(2, 'Priya Sharma', 'priya@gmail.com', 'CSE', 3, 9.50),
(3, 'Rahul Reddy', 'rahul@gmail.com', 'IT', 2, 8.70),
(4, 'Sneha Rao', 'sneha@gmail.com', 'AI & DS', 3, 9.10),
(5, 'Kiran Kumar', 'kiran@gmail.com', 'CSE', 2, 8.40),
(6, 'Ananya Singh', 'ananya@gmail.com', 'IT', 3, 9.30),
(7, 'Vikram Das', 'vikram@gmail.com', 'AI & DS', 2, 7.90),
(8, 'Meera Patel', 'meera@gmail.com', 'CSE', 3, 8.90);

-- 2. Academic Performance
INSERT INTO academic_performance
(student_id, subject_name, marks_obtained, max_marks, semester)
VALUES
(1, 'Python', 92, 100, 5),
(1, 'DBMS', 88, 100, 5),
(1, 'DSA', 95, 100, 5),
(2, 'Python', 96, 100, 5),
(2, 'DBMS', 94, 100, 5),
(2, 'DSA', 91, 100, 5),
(3, 'Python', 78, 100, 4),
(3, 'DBMS', 82, 100, 4),
(3, 'DSA', 75, 100, 4),
(4, 'Python', 90, 100, 5),
(4, 'DBMS', 93, 100, 5),
(4, 'DSA', 89, 100, 5),
(5, 'Python', 80, 100, 4),
(5, 'DBMS', 85, 100, 4),
(5, 'DSA', 79, 100, 4);

-- 3. Attendance
INSERT INTO attendance
(student_id, total_classes, attended_classes, semester)
VALUES
(1, 100, 92, 5),
(2, 100, 96, 5),
(3, 100, 75, 4),
(4, 100, 88, 5),
(5, 100, 82, 4),
(6, 100, 90, 5),
(7, 100, 68, 4),
(8, 100, 94, 5);

-- 4. Technical Skills
INSERT INTO technical_skills
(student_id, skill_name, skill_score)
VALUES
(1, 'Python', 90), (1, 'SQL', 85), (1, 'DSA', 80),
(2, 'Python', 95), (2, 'SQL', 92), (2, 'DSA', 90),
(3, 'Python', 75), (3, 'SQL', 80), (3, 'DSA', 70),
(4, 'Python', 88), (4, 'SQL', 90), (4, 'DSA', 85),
(5, 'Python', 80), (5, 'SQL', 75), (5, 'DSA', 78),
(6, 'Python', 92), (6, 'SQL', 88), (6, 'DSA', 90),
(7, 'Python', 65), (7, 'SQL', 70), (7, 'DSA', 60),
(8, 'Python', 90), (8, 'SQL', 95), (8, 'DSA', 88);
