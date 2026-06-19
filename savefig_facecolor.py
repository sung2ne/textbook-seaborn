import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="darkgrid")
fig, ax = plt.subplots(figsize=(8, 6), facecolor="#1e1e2e")  # 진한 배경
ax.set_facecolor("#1e1e2e")

sns.scatterplot(data=tips, x="total_bill", y="tip", ax=ax, color="cyan", alpha=0.7)
ax.set_title("다크 테마 차트", color="white")
ax.tick_params(colors="white")
ax.xaxis.label.set_color("white")
ax.yaxis.label.set_color("white")

# facecolor="w": 흰 배경으로 저장 (Figure 배경색 덮어쓰기)
# facecolor="auto": Figure의 facecolor 그대로 저장
plt.savefig("chart_dark.png", dpi=150, bbox_inches="tight", facecolor="auto")
plt.show()
