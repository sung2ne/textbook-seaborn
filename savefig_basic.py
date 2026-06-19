import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(8, 6))
sns.boxplot(data=tips, x="day", y="total_bill", ax=ax)
ax.set_title("요일별 총 금액")

# 저장
plt.savefig("chart.png")
plt.show()
