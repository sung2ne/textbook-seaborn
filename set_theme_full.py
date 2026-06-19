import seaborn as sns
import matplotlib.pyplot as plt

# 발표용 설정: 흰 배경, 큰 글씨, 중립적 색상
sns.set_theme(
    style="ticks",
    context="talk",
    palette="colorblind",
    font="sans-serif",
    font_scale=1.2
)

tips = sns.load_dataset("tips")

g = sns.relplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="time",
    col="smoker"
)
g.set_axis_labels("총 금액 ($)", "팁 ($)")
g.set_titles("{col_name}")

plt.show()
