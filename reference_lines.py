import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
mean_tip = tips["tip"].mean()

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(9, 6))

sns.scatterplot(data=tips, x="total_bill", y="tip", ax=ax, alpha=0.5)

# 평균 팁 기준선
ax.axhline(
    y=mean_tip,
    color="red",
    linestyle="--",
    linewidth=1.5,
    label=f"평균 팁: ${mean_tip:.2f}"
)

ax.legend()
ax.set_title("평균 팁 기준선 표시")
plt.show()
