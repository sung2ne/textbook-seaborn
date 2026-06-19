import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# 전역 설정: whitegrid
sns.set_theme(style="whitegrid")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# 첫 번째 차트: 전역 설정(whitegrid) 그대로
sns.boxplot(data=tips, x="day", y="total_bill", ax=ax1)
ax1.set_title("whitegrid (전역 설정)")

# 두 번째 차트: dark 스타일로 일시 변경
with sns.axes_style("dark"):
    sns.boxplot(data=tips, x="day", y="total_bill", ax=ax2)
ax2.set_title("dark (일시 변경)")

plt.tight_layout()
plt.show()
