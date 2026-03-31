def convert_nl_to_sql(nl_query):
    nl_query = nl_query.lower()

    if "top students in math" in nl_query:
        return "SELECT name, subject, marks, grade FROM students WHERE subject='Math' AND marks > 80;"

    elif "all students with grade a" in nl_query:
        return "SELECT name, subject, marks, grade FROM students WHERE grade='A';"

    elif "students in science" in nl_query:
        return "SELECT name, subject, marks, grade FROM students WHERE subject='Science';"

    elif "all students" in nl_query:
        return "SELECT * FROM students;"

    else:
        return "SELECT * FROM students;"