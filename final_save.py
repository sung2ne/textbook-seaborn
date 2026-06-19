import seaborn as sns
import matplotlib.pyplot as plt

# 발표용 설정
sns.set_theme(
    style="ticks",
    context="talk",
    palette="colorblind",
    font_scale=1.1
)

penguins = sns.load_dataset("penguins")

# 최종 차트 작성
g = sns.pairplot(
    penguins,
    hue="species",
    diag_kind="kde",
    corner=True,
    plot_kws={"alpha": 0.5}
)
g.figure.suptitle("펭귄 종별 신체 특징 비교", y=1.02, fontsize=16)

# 발표 슬라이드용으로 저장 (PNG, 150 DPI)
g.savefig("penguin_pairplot_presentation.png", dpi=150)

# 보고서 제출용으로 저장 (PDF, 벡터)
g.savefig("penguin_pairplot_report.pdf")

print("저장 완료.")
print("  발표용: penguin_pairplot_presentation.png (150 DPI)")
print("  보고서용: penguin_pairplot_report.pdf (벡터)")
