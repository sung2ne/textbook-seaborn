import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# PairGrid 생성
g = sns.PairGrid(penguins, hue="species")

# 위 삼각형: 산점도
g.map_upper(sns.scatterplot, alpha=0.5)

# 아래 삼각형: KDE 등고선
g.map_lower(sns.kdeplot)

# 대각선: 히스토그램
g.map_diag(sns.histplot, kde=True)

# 범례 추가
g.add_legend()

plt.show()
