import os

import matplotlib
matplotlib.use("Agg")  # non-GUI backend: renders to file only, avoids the
                        # Windows access-violation crash seen with plt.show()
import matplotlib.pyplot as plt

from StudentDbConnection import get_connection


def get_expense_by_department():
    conn = get_connection()
    if not conn:
        return []

    cursor = conn.cursor(dictionary=True, buffered=True)
    cursor.execute("""
        SELECT department, SUM(salary) AS total_expense
        FROM employees
        WHERE department IN ('CSE', 'ECE', 'EEE')
        GROUP BY department
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def sort_by_department(data):
    order = {'CSE': 0, 'ECE': 1, 'EEE': 2}
    return sorted(data, key=lambda x: order.get(x['department'], 99))


def plot_expenses(data):
    color_map = {'CSE': 'red', 'ECE': 'blue', 'EEE': 'yellow'}

    departments = [row['department'] for row in data]
    expenses = [float(row['total_expense']) for row in data]
    colors = [color_map.get(dept, 'gray') for dept in departments]

    plt.figure(figsize=(8, 5))
    bars = plt.bar(departments, expenses, color=colors, edgecolor='black')

    for bar, val in zip(bars, expenses):
        plt.text(bar.get_x() + bar.get_width() / 2, val, f'{val:,.0f}',
                  ha='center', va='bottom', fontsize=9)

    plt.xlabel("Department")
    plt.ylabel("Total Expense (Salary)")
    plt.title("Employee Salary Expense by Department")
    plt.tight_layout()

    folder = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(folder, "expense_report.png")
    plt.savefig(filepath)
    plt.close()

    print(f"Saved chart -> {filepath}")
    os.startfile(filepath)  # opens the image automatically in your default viewer


if __name__ == "__main__":
    data = get_expense_by_department()
    if not data:
        print("No data found.")
    else:
        sorted_data = sort_by_department(data)
        print(sorted_data)
        plot_expenses(sorted_data)