# AI Student Marks Query System using AlloyDB

## Use Case
Querying student marks data using simple English.

---

## Project Overview
This project is a simple AI-based system that allows users to query student marks data using natural language.

Users can enter queries in plain English, and the system converts them into SQL queries, executes them on the database, and displays the results in a table format. It also provides an option to save the results as a CSV file.

---

## Dataset
Custom student marks dataset stored in AlloyDB (PostgreSQL).

---

## Features
- Convert natural language to SQL queries
- Execute queries on the database
- Display results in table format
- Show total number of records
- Handle empty results gracefully
- Export results to CSV file

---

## Example Queries
- Show top students in Math  
- List all students with grade A  
- Show students in Science  

---

## Technologies Used
- Python  
- AlloyDB (PostgreSQL)  
- psycopg2  

---

## How to Run

```bash
pip install -r requirements.txt
python test_query.py