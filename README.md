# Student Performance Tracker

## Brief Project Description
The **Student Performance Tracker** is a Python-based application designed to organize and manage student records and academic performance. Using a persistent `students.json` dataset, the application allows users to view student information, search for specific records, add or update student grades, and generate academic grade summaries. It aims to make student record management more organized, convenient, and efficient.

## Problem Statement
Managing student records and academic grades can become difficult when information is stored and organized manually. Finding specific student records and reviewing their performance across different subjects can also be time-consuming. The Student Performance Tracker addresses this by providing a centralized system where users can easily view, search, manage, and summarize student information and subject grades.

## Target Users
- **Teachers and Advisers:** To record, update, and monitor student grades across multiple subjects.
- **School Personnel:** To quickly retrieve and organize student academic records by ID, name, or section.

## Core Features
1. **View Student Records** – Displays all saved student records, including IDs, full names, sections, and grades across 11 subjects.
2. **Search Student Records** – Searches for specific student entries by Student ID or Name.
3. **Add Student Records** – Adds new students with unique ID validation and numeric grade validation (0–100), saving directly to `students.json`.
4. **Edit Student Records** – Updates an existing student's name, section, or individual subject grades.
5. **Delete Student Records** – Removes a student record after user confirmation.
6. **View Grade Summary** – Calculates and displays a student's general average across all 11 tracked subjects.

## Repository Structure
```text
├── data/
│   └── students.json             # Persistent JSON dataset storing student records
├── docs/
│   ├── Project_Proposal_Draft.pdf # Milestone 1 project proposal document
│                       
├── src/
│   ├── main.py                   # Main menu loop and user interface
│   └── student_operations.py     # CRUD operations, JSON file handling, and grade summaries
└── README.md                     # Project overview and documentation 
