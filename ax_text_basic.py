import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="whitegrid")

fig, ax = plt.subplots(figsize=(8, 6))
sns.scatterplot(data=tips, x="total_bill", y="tip", ax=ax, alpha=0.6)

# 특정 좌표에 텍스트 추가
ax.text(
    x=45, y=9.5,           # 텍스트 위치 (데이터 좌표)
    s="이상치",             # 표시할 텍스트
    fontsize=12,
    color="red",
    fontweight="bold"
)

ax.set_title("팁 데이터 산점도")
plt.show()
