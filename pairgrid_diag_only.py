import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# map_offdiag: 비대각선(상삼각+하삼각) 전체에 동일한 차트 적용
g = sns.PairGrid(penguins, hue="species")
g.map_offdiag(sns.scatterplot, alpha=0.4)
g.map_diag(sns.kdeplot)
g.add_legend()

plt.show()
