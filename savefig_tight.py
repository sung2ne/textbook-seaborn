import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

g = sns.relplot(
    data=tips,
    x="total_bill",
    y="tip",
    col="time",
    hue="smoker",
    height=5
)
g.figure.suptitle("시간대별 팁 분포", y=1.03)

# bbox_inches="tight": 제목 등이 잘리지 않게 자동 조정
plt.savefig("relplot.png", dpi=150, bbox_inches="tight")
plt.show()
