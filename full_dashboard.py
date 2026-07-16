import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


def plot_dashboard(net_data, enrollment_data, capacity_data):
    color_map = {'CSE': 'red', 'ECE': 'blue', 'ISE': 'yellow'}
    light_color_map = {'CSE': '#f4a6a6', 'ECE': '#a6a6f4', 'ISE': '#f4f4a6'}
    departments = list(net_data.keys())

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(20, 6))

    # ---------- PANEL 1: Annual Net Profit / Loss (striped) ----------
    values = [net_data[d] for d in departments]
    colors = [color_map[d] for d in departments]

    bars1 = ax1.bar(departments, values, color=colors, edgecolor='black', hatch='//')
    for bar, val in zip(bars1, values):
        h = bar.get_height()
        va = 'bottom' if h >= 0 else 'top'
        ax1.text(bar.get_x() + bar.get_width()/2, h, f'${int(val):,}',
                  ha='center', va=va, fontweight='bold')
    ax1.axhline(0, color='black', linewidth=1.5)
    ax1.set_title("Annual Net Profit / Loss")
    ax1.set_ylabel("Net Financial Balance ($)")
    ax1.grid(axis='y', linestyle='--', alpha=0.5)

    # ---------- PANEL 2: Enrollment vs Capacity Limit ----------
    x = np.arange(len(departments))
    width = 0.35
    enrolled = [enrollment_data[d] for d in departments]
    capacity = [capacity_data[d] for d in departments]
    solid_colors = [color_map[d] for d in departments]
    striped_colors = [light_color_map[d] for d in departments]

    b_enrolled = ax2.bar(x - width/2, enrolled, width, color=solid_colors, edgecolor='black')
    b_capacity = ax2.bar(x + width/2, capacity, width, color=striped_colors, edgecolor='black', hatch='//')

    for bar in list(b_enrolled) + list(b_capacity):
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, h, f'{int(h)}',
                  ha='center', va='bottom', fontweight='bold')

    ax2.set_xticks(x)
    ax2.set_xticklabels(departments)
    ax2.set_ylabel("Headcount")
    ax2.set_title("Enrollment vs. Capacity Limit")
    ax2.grid(axis='y', linestyle='--', alpha=0.5)

    legend_patches = [
        mpatches.Patch(facecolor='white', edgecolor='black', hatch='//', label='Profit / Loss (Striped)'),
        mpatches.Patch(facecolor='gray', edgecolor='black', label='Enrolled Students (Solid)'),
        mpatches.Patch(facecolor='lightgray', edgecolor='black', hatch='//', label='Capacity Limit (Striped)'),
        mpatches.Patch(color='red', label='CSE (Red)'),
        mpatches.Patch(color='blue', label='ECE (Blue)'),
        mpatches.Patch(color='yellow', label='ISE (Yellow)'),
    ]
    ax2.legend(handles=legend_patches, loc='upper left', fontsize=7)

    # ---------- PANEL 3: ML Regression — Profitability Trend ----------
    x_vals = np.array(enrolled, dtype=float)   # Number of Enrolled Students
    y_vals = np.array(values, dtype=float)     # Net Financial Balance

    n = len(x_vals)
    m = (n * np.sum(x_vals * y_vals) - np.sum(x_vals) * np.sum(y_vals)) / \
        (n * np.sum(x_vals ** 2) - np.sum(x_vals) ** 2)
    c = (np.sum(y_vals) - m * np.sum(x_vals)) / n

    x_line = np.linspace(0, max(x_vals) * 1.2, 100)
    y_line = m * x_line + c

    ax3.plot(x_line, y_line, color='purple', linestyle='--', linewidth=2, label='Linear Fit (Trend)')
    for dept in departments:
        ax3.scatter(enrollment_data[dept], net_data[dept], color=color_map[dept],
                    s=150, edgecolor='black', zorder=3, label=f'{dept} Data Point')

    ax3.axhline(0, color='gray', linewidth=1)
    ax3.set_xlabel("Number of Enrolled Students")
    ax3.set_ylabel("Net Financial Balance ($)")
    ax3.set_title("ML Regression: Profitability Trend")
    ax3.legend(fontsize=8)
    ax3.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()

    print(f"Regression equation: y = {m:.2f}x + {c:.2f}")


if __name__ == "__main__":
    net_data = {'CSE': 400000, 'ECE': 0, 'ISE': -200000}
    enrollment_data = {'CSE': 260, 'ECE': 120, 'ISE': 40}
    capacity_data = {'CSE': 300, 'ECE': 200, 'ISE': 120}

    plot_dashboard(net_data, enrollment_data, capacity_data)


