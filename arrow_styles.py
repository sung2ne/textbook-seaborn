import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
sns.set_theme(style="whitegrid")

arrow_styles = ["->", "-|>", "fancy"]
descriptions = ["기본 화살표", "삼각형 화살표", "fancy 스타일"]

for ax, style, desc in zip(axes, arrow_styles, descriptions):
    sns.scatterplot(data=tips, x="total_bill", y="tip", ax=ax, alpha=0.4)
    ax.annotate(
        text=desc,
        xy=(45, 8),
        xytext=(25, 9.5),
        fontsize=10,
        arrowprops=dict(arrowstyle=style, color="darkred", lw=1.5)
    )
    ax.set_title(f"arrowstyle='{style}'")

plt.tight_layout()
plt.show()
