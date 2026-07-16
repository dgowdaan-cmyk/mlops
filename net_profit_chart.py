import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def plot_net_position(net_data):
    color_map = {'CSE': 'red', 'ECE': 'blue', 'ISE': 'yellow'}

    departments = list(net_data.keys())
    values = [net_data[d] for d in departments]
    colors = [color_map.get(d, 'gray') for d in departments]

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(departments, values, color=colors, edgecolor='black')

    for bar, val in zip(bars, values):
        height = bar.get_height()
        va = 'bottom' if height >= 0 else 'top'
        ax.text(bar.get_x() + bar.get_width() / 2, height,
                f'${int(val):,}', ha='center', va=va, fontweight='bold')

    ax.axhline(0, color='black', linewidth=1.5)
    ax.set_xlabel("Department")
    ax.set_ylabel("Net Financial Position ($)")
    ax.set_title("Net Profit / Loss Summary by Department (Annual)")

    baseline_patch = mpatches.Patch(color='lightgray', label='Y=0 Baseline (Break-even)')
    legend_patches = [baseline_patch]
    for dept in departments:
        legend_patches.append(mpatches.Patch(color=color_map.get(dept, 'gray'), label=f'{dept} ({color_map.get(dept, "gray").capitalize()})'))
    ax.legend(handles=legend_patches, loc='upper left')

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    net_data = {'CSE': 15000, 'ECE': 12000, 'ISE':  +0}
    plot_net_position(net_data)
