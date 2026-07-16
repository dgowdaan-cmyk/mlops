import os

import matplotlib
matplotlib.use("Agg")  # non-GUI backend: renders to file only, avoids the
                        # Windows access-violation crash seen with plt.show()
import matplotlib.pyplot as plt
import numpy as np

from StudentDbConnection import get_connection


def get_base_expense_by_department():
    conn = get_connection()
    if not conn:
        return {}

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
    return {row['department']: float(row['total_expense']) for row in rows}


def calculate_projections(base_values, increments):
    """
    base_values: dict like {'CSE': 720000, 'ECE': 540000, 'EEE': 480000}
    increments: list of percentage increments e.g. [0, 10, 20, ..., 100]
    Returns: dict of dept -> list of projected values
    """
    projections = {dept: [] for dept in base_values}
    for dept, base in base_values.items():
        for pct in increments:
            projected = base * (1 + pct / 100)
            projections[dept].append(projected)
    return projections


def plot_projections(projections, increments):
    color_map = {'CSE': 'red', 'ECE': 'blue', 'EEE': 'yellow'}
    labels = ['Base'] + [f'+{p}%' for p in increments[1:]]

    x = np.arange(len(increments))
    width = 0.25
    departments = list(projections.keys())

    fig, ax = plt.subplots(figsize=(14, 7))

    for i, dept in enumerate(departments):
        offset = (i - 1) * width
        bars = ax.bar(x + offset, projections[dept], width,
                       label=f'{dept} Department', color=color_map.get(dept, 'gray'))
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, height,
                    f'${int(height):,}', ha='center', va='bottom',
                    rotation=90, fontsize=7)

    ax.set_xlabel("Student Body Percentage Increments")
    ax.set_ylabel("Total 12-Month Salary Budget ($)")
    ax.set_title("Departmental Faculty Salary Budget Projections up to 100% Student Growth (12-Month Calculations)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend()
    plt.tight_layout()

    folder = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(folder, "salary_projection.png")
    plt.savefig(filepath)
    plt.close()

    print(f"Saved chart -> {filepath}")
    os.startfile(filepath)  # opens the image automatically in your default viewer


if __name__ == "__main__":
    base_values = get_base_expense_by_department()
    if not base_values:
        print("No data found.")
    else:
        increments = list(range(0, 101, 10))  # 0,10,20,...,100
        projections = calculate_projections(base_values, increments)
        plot_projections(projections, increments)
        +