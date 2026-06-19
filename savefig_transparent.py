import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="ticks")
fig, ax = plt.subplots(figsize=(8, 6))
sns.scatterplot(data=tips, x="total_bill", y="tip", ax=ax, alpha=0.6)
ax.set_title("팁 데이터")

# transparent=True: 배경을 투명하게
plt.savefig(
    "chart_transparent.png",
    dpi=150,
    bbox_inches="tight",
    transparent=True
)
plt.show()
