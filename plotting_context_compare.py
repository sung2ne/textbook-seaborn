import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
contexts = ["paper", "notebook", "talk", "poster"]

fig, axes = plt.subplots(1, 4, figsize=(24, 5))

for ax, ctx in zip(axes, contexts):
    with sns.plotting_context(ctx):
        sns.barplot(
            data=tips,
            x="day",
            y="total_bill",
            ax=ax
        )
    ax.set_title(f"context: {ctx}")
    ax.set_xlabel("")
    ax.set_ylabel("")

plt.suptitle("4가지 plotting_context 비교", y=1.02)
plt.tight_layout()
plt.show()
