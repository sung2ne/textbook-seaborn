import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="whitegrid")

fig, ax = plt.subplots(figsize=(9, 6))
sns.scatterplot(data=tips, x="total_bill", y="tip", ax=ax, alpha=0.5)

# 화살표로 특정 포인트 강조
ax.annotate(
    text="이상치: 팁이 매우 큽니다",   # 텍스트
    xy=(50.81, 10),                    # 화살표 끝점 (가리키는 위치)
    xytext=(38, 9),                    # 텍스트 위치
    fontsize=11,
    color="red",
    arrowprops=dict(
        arrowstyle="->",               # 화살표 스타일
        color="red",
        lw=1.5
    )
)

ax.set_title("이상치 강조 예시")
plt.show()
