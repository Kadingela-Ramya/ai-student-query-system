from app.nl_to_sql import convert_nl_to_sql
from app.query_runner import run_query

def print_table(results):
    if not results:
        print("\nNo matching records found for your query.")
        print("Try a different question.")
        return

    # Headers (you can customize if needed)
    headers = ["ID", "Name", "Marks"][:len(results[0])]

    # Print table header
    print()
    print("  ".join(header.ljust(10) for header in headers))
    print("-" * (len(headers) * 12))

    # Print rows
    for row in results:
        print("  ".join(str(value).ljust(10) for value in row))

    # Print total count
    print(f"\nTotal records found: {len(results)}")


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

        # Convert NL to SQL
        sql_query = convert_nl_to_sql(user_query)

        # ✅ Clean SQL Display
        print("\nInterpreted Query (SQL):")
        print(f"→ {sql_query}")

        # Run query
        results = run_query(sql_query)

        # ✅ Friendly message
        print("\nHere are the results for your query:")

        # ✅ Table format + count + empty handling
        print_table(results)


if __name__ == "__main__":
    main()