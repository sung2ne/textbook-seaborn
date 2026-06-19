import seaborn as sns
import matplotlib.pyplot as plt

# 발표용 최종 설정
sns.set_theme(
    style="ticks",
    context="talk",
    font_scale=1.1
)

# 학교 색상 기반 팔레트
presentation_palette = sns.color_palette(["#005BAC", "#F4801A", "#00A86B"])
sns.set_palette(presentation_palette)

penguins = sns.load_dataset("penguins")

sns.pairplot(
    penguins,
    hue="species",
    diag_kind="kde",
    corner=True,
    plot_kws={"alpha": 0.6}
)
plt.suptitle("펭귄 변수 관계 (발표용)", y=1.02)
plt.savefig("presentation_pairplot.png", dpi=150, bbox_inches="tight")
plt.show()
