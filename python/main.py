
import mysql.connector
import csv

import os
from dotenv import load_dotenv

load_dotenv()

def connect_database():
    return mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
    )


def display_report(query, title, formatter):
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(query)
    results = cursor.fetchall()

    print(f"\n{title}")
    print("-" * 60)

    for row in results:
        formatter(row)

    cursor.close()
    connection.close()


def view_students():
    query = """
        SELECT student_id, full_name, department, cgpa
        FROM students
    """

    display_report(query, "STUDENT DETAILS",
        lambda r: print(
            f"ID: {r[0]} | Name: {r[1]} | "
            f"Department: {r[2]} | CGPA: {r[3]}"
        ))


def academic_report():
    query = "SELECT * FROM student_average_marks"

    display_report(query, "ACADEMIC PERFORMANCE",
        lambda r: print(
            f"{r[1]} | Average Marks: {r[3]}"
        ))


def attendance_report():
    query = """
        SELECT s.full_name,
               (a.attended_classes / a.total_classes) * 100
        FROM students s
        JOIN attendance a ON s.student_id = a.student_id
    """

    display_report(query, "ATTENDANCE REPORT",
        lambda r: print(f"{r[0]} | Attendance: {r[1]:.2f}%"))


def skills_report():
    query = """
        SELECT s.full_name, AVG(t.skill_score)
        FROM students s
        JOIN technical_skills t ON s.student_id = t.student_id
        GROUP BY s.student_id, s.full_name
        ORDER BY AVG(t.skill_score) DESC
    """

    display_report(query, "TECHNICAL SKILLS REPORT",
        lambda r: print(f"{r[0]} | Average Skills: {r[1]:.2f}"))


def placement_report():
    query = """
        SELECT
            s.student_id,
            s.full_name,
            COALESCE(ap.avg_marks, 0),
            COALESCE(at.attendance, 0),
            COALESCE(ts.avg_skill, 0)
        FROM students s
        LEFT JOIN (
            SELECT student_id, AVG(marks_obtained) AS avg_marks
            FROM academic_performance
            GROUP BY student_id
        ) ap ON s.student_id = ap.student_id
        LEFT JOIN (
            SELECT student_id,
                   AVG(attended_classes / total_classes) * 100 AS attendance
            FROM attendance
            GROUP BY student_id
        ) at ON s.student_id = at.student_id
        LEFT JOIN (
            SELECT student_id, AVG(skill_score) AS avg_skill
            FROM technical_skills
            GROUP BY student_id
        ) ts ON s.student_id = ts.student_id
    """

    connection = connect_database()
    cursor = connection.cursor()
    cursor.execute(query)

    print("\nPLACEMENT READINESS REPORT")
    print("-" * 60)

    for r in cursor.fetchall():
        score = (
            float(r[2]) * 0.40 +
            float(r[3]) * 0.20 +
            float(r[4]) * 0.40
        )

        status = "Ready" if score >= 75 else "Needs Improvement"

        print(f"Name: {r[1]}")
        print(f"Readiness Score: {score:.2f}/100")
        print(f"Status: {status}")
        print("-" * 60)

    cursor.close()
    connection.close()


def export_placement_report():
    connection = connect_database()
    cursor = connection.cursor()

    query = """
        SELECT
            s.full_name,
            COALESCE(ap.avg_marks, 0),
            COALESCE(at.attendance, 0),
            COALESCE(ts.avg_skill, 0)
        FROM students s
        LEFT JOIN (
            SELECT student_id, AVG(marks_obtained) AS avg_marks
            FROM academic_performance
            GROUP BY student_id
        ) ap ON s.student_id = ap.student_id
        LEFT JOIN (
            SELECT student_id,
                   AVG(attended_classes / total_classes) * 100 AS attendance
            FROM attendance
            GROUP BY student_id
        ) at ON s.student_id = at.student_id
        LEFT JOIN (
            SELECT student_id, AVG(skill_score) AS avg_skill
            FROM technical_skills
            GROUP BY student_id
        ) ts ON s.student_id = ts.student_id
    """

    cursor.execute(query)
    results = cursor.fetchall()

    os.makedirs("reports", exist_ok=True)

    with open("reports/placement_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Student Name", "Academic Average",
            "Attendance", "Technical Skills",
            "Readiness Score", "Status"
        ])

        for r in results:
            score = (
                float(r[1]) * 0.40 +
                float(r[2]) * 0.20 +
                float(r[3]) * 0.40
            )

            status = "Ready" if score >= 75 else "Needs Improvement"

            writer.writerow([
                r[0], round(float(r[1]), 2),
                round(float(r[2]), 2),
                round(float(r[3]), 2),
                round(score, 2), status
            ])

    cursor.close()
    connection.close()

    print("Placement report exported successfully!")
    print("Location: reports/placement_report.csv")


while True:
    print("\n===== STUDENT PERFORMANCE ANALYZER =====")
    print("1. View Students")
    print("2. Academic Performance")
    print("3. Attendance Report")
    print("4. Technical Skills")
    print("5. Placement Readiness")
    print("6. Exit")
    print("7. Export Placement Report")

    choice = input("Enter your choice: ")

    if choice == "1":
        view_students()
    elif choice == "2":
        academic_report()
    elif choice == "3":
        attendance_report()
    elif choice == "4":
        skills_report()
    elif choice == "5":
        placement_report()
    elif choice == "6":
        print("Thank you for using Student Performance Analyzer!")
        break
    elif choice == "7":
        export_placement_report()
    else:
        print("Invalid choice. Please try again.")
