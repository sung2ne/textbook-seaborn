import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
styles = ["darkgrid", "whitegrid", "dark", "white", "ticks"]

fig, axes = plt.subplots(1, 5, figsize=(20, 4))

for ax, style in zip(axes, styles):
    with sns.axes_style(style):
        sns.boxplot(
            data=tips,
            x="day",
            y="total_bill",
            ax=ax
        )
    ax.set_title(style)
    ax.set_xlabel("")
    ax.set_ylabel("")

plt.suptitle("5가지 Seaborn 스타일 비교", y=1.02)
plt.tight_layout()
plt.show()
