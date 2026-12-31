
USE student_performance_db;

-- 1. VIEW: Student Average Academic Marks
CREATE OR REPLACE VIEW student_average_marks AS
SELECT
    s.student_id,
    s.full_name,
    s.department,
    ROUND(AVG(a.marks_obtained), 2) AS average_marks
FROM students s
JOIN academic_performance a
    ON s.student_id = a.student_id
GROUP BY
    s.student_id,
    s.full_name,
    s.department;


-- 2. STORED PROCEDURE: Get Student Performance
DELIMITER //

CREATE PROCEDURE GetStudentPerformance(IN studentID INT)
BEGIN
    SELECT
        s.student_id,
        s.full_name,
        a.subject_name,
        a.marks_obtained,
        a.semester
    FROM students s
    JOIN academic_performance a
        ON s.student_id = a.student_id
    WHERE s.student_id = studentID;
END //

DELIMITER ;


-- 3. TRIGGER: Validate Student Marks
DELIMITER //

CREATE TRIGGER validate_student_marks
BEFORE INSERT ON academic_performance
FOR EACH ROW
BEGIN
    IF NEW.marks_obtained > NEW.max_marks
       OR NEW.marks_obtained < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Invalid marks entered';
    END IF;
END //

DELIMITER ;
