import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="whitegrid")

# 웹/화면용: 100 DPI
fig, ax = plt.subplots(figsize=(8, 6))
sns.boxplot(data=tips, x="day", y="total_bill", ax=ax)
ax.set_title("요일별 총 금액")
plt.savefig("chart_web.png", dpi=100)

# 보고서/발표용: 150 DPI
plt.savefig("chart_report.png", dpi=150)

# 논문/인쇄용: 300 DPI
plt.savefig("chart_print.png", dpi=300)

plt.show()
