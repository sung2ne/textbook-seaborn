import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# pairplot은 PairGrid 반환
g = sns.pairplot(penguins, hue="species", corner=True)

# g.savefig(): bbox_inches="tight"가 기본 적용됨
g.savefig("pairplot.png", dpi=150)

plt.show()
