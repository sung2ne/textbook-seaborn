import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(9, 6))
sns.scatterplot(data=tips, x="total_bill", y="tip", ax=ax, alpha=0.5)

# 배경 박스가 있는 텍스트
ax.annotate(
    text="토요일 저녁\n팁이 가장 많습니다",
    xy=(45, 8),
    xytext=(28, 9),
    fontsize=11,
    bbox=dict(
        boxstyle="round,pad=0.3",   # 모서리 둥글게
        facecolor="lightyellow",    # 박스 배경색
        edgecolor="orange",         # 테두리 색
        alpha=0.8                   # 투명도
    ),
    arrowprops=dict(
        arrowstyle="->",
        color="orange",
        lw=1.5
    )
)

ax.set_title("텍스트 박스 스타일링")
plt.show()
