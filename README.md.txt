# Task 3 - AI Student Marks Query System using AlloyDB

## Use Case
Querying student marks data using natural language to find academic performance insights.

## Project Overview
This mini project demonstrates an AI-enabled database feature using AlloyDB for PostgreSQL. Users can enter natural language queries, which are converted into SQL queries and executed on the student marks dataset.

## Dataset
Custom student marks dataset stored in AlloyDB.

## Features
- Natural language to SQL conversion
- Query execution on AlloyDB
- Meaningful results based on user query

## Example Queries
- Show top students in Math
- List all students with grade A
- Show students in Science

## Technologies Used
- Python
- PostgreSQL / AlloyDB
- psycopg2

## How to Run
```bash
pip install -r requirements.txt
python -m app.main