import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# FacetGrid 반환 (Figure-level 함수)
g = sns.relplot(
    data=tips,
    x="total_bill",
    y="tip",
    col="time",
    hue="smoker"
)

# 첫 번째 칸의 Axes에 주석 추가
ax = g.axes[0, 0]   # 0행 0열 Axes
ax.annotate(
    text="최대 팁",
    xy=(48, 9),
    xytext=(30, 9.5),
    fontsize=10,
    arrowprops=dict(arrowstyle="->", color="gray")
)

g.figure.suptitle("시간대·흡연 여부별 팁 분포", y=1.03)
plt.show()
