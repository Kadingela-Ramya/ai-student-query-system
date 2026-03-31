from app.nl_to_sql import convert_nl_to_sql
from app.query_runner import run_query

def main():
    print("======================================")
    print(" AI Student Marks Query System")
    print(" AlloyDB Natural Language Query Demo")
    print("======================================")

    while True:
        user_query = input("\nEnter your natural language query (or type 'exit'): ")

        if user_query.lower() == "exit":
            print("Exiting...")
            break

        sql_query = convert_nl_to_sql(user_query)
        print("\nGenerated SQL Query:")
        print(sql_query)

        results = run_query(sql_query)

        print("\nQuery Results:")
        if results:
            for row in results:
                print(row)
        else:
            print("No results found.")

if __name__ == "__main__":
    main()