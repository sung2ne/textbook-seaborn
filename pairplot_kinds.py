import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# kind: 비대각선 차트 유형 — "scatter"(기본), "reg", "kde", "hist"
# diag_kind: 대각선 차트 유형 — "auto", "hist", "kde", None
sns.pairplot(
    penguins,
    hue="species",
    kind="scatter",
    diag_kind="kde",
    plot_kws={"alpha": 0.5}   # 비대각선 차트에 전달할 파라미터
)

plt.show()
