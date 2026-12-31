# Student Performance & Placement Readiness Analyzer

## Project Overview
A Python and MySQL-based project that analyzes student academic performance, attendance, and technical skills to estimate placement readiness.

## Technologies Used
- Python
- MySQL
- MySQL Workbench
- SQL
- CSV

## Features
- View student details
- Analyze academic performance
- Generate attendance reports
- Analyze technical skills
- Calculate placement readiness scores
- Export placement reports to CSV

## Database
The project uses four MySQL tables:
- students
- academic_performance
- attendance
- technical_skills

It also uses SQL joins, aggregate functions, subqueries, views, stored procedures, and triggers.

## Placement Readiness Formula
Readiness Score = (Academic Score × 40%) + (Attendance × 20%) + (Technical Skills × 40%)

This is an illustrative scoring model for the project.

## Project Structure
```text
Student-Performance-Analyzer/
├── database/
├── python/
├── reports/
├── tests/
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run
1. Install the required packages:
   `py -m pip install -r requirements.txt`
2. Create the MySQL database using the SQL scripts in the `database` folder.
3. Configure your MySQL connection.
4. Run:
   `py python/main.py`

## Author
Akeera