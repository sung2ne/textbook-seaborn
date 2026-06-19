import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.set_theme(style="ticks", context="talk")
fig, ax = plt.subplots(figsize=(8, 6))
sns.boxplot(data=tips, x="day", y="total_bill", palette="colorblind", ax=ax)
ax.set_title("요일별 총 금액")
ax.set_xlabel("요일")
ax.set_ylabel("총 금액 ($)")

# PNG: 웹/발표 자료
plt.savefig("chart.png", dpi=150, bbox_inches="tight")

# PDF: 논문 (벡터, 크기 변환에도 선명)
plt.savefig("chart.pdf", bbox_inches="tight")

# SVG: 벡터 형식 (Illustrator, Inkscape 등에서 편집 가능)
plt.savefig("chart.svg", bbox_inches="tight")

plt.show()
print("저장 완료: chart.png, chart.pdf, chart.svg")
