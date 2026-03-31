from app.nl_to_sql import convert_nl_to_sql
from app.query_runner import run_query
import csv   # ✅ Added for CSV

def print_table(results):
    if not results:
        print("\nNo matching records found for your query.")
        print("Try a different question.")
        return

    headers = ["Name", "Subject", "Marks", "Grade"][:len(results[0])]

    print("\n" + "  ".join(h.ljust(10) for h in headers))
    print("-" * (len(headers) * 12))

    for row in results:
        print("  ".join(str(val).ljust(10) for val in row))

    print(f"\nTotal records found: {len(results)}")


# ✅ NEW FUNCTION
def save_to_csv(results):
    if not results:
        return

    headers = ["Name", "Subject", "Marks", "Grade"][:len(results[0])]

    with open("results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(results)

    print("\nResults saved to results.csv")


def main():
    print("======================================")
    print(" AI Student Marks Query System")
    print("======================================")

    while True:
        user_query = input("\nEnter your query (or type 'exit'): ")

        if user_query.lower() == "exit":
            print("Exiting...")
            break

        sql_query = convert_nl_to_sql(user_query)

        print("\nInterpreted Query (SQL):")
        print(f"→ {sql_query}")

        results = run_query(sql_query)

        print("\nHere are the results for your query:")

        print_table(results)

        # ✅ ASK USER TO SAVE
        choice = input("\nDo you want to save results as CSV? (yes/no): ")

        if choice.lower() == "yes":
            save_to_csv(results)


if __name__ == "__main__":
    main()