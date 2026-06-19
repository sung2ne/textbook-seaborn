import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# hue="species"로 종별 색상 구분
sns.pairplot(penguins, hue="species", diag_kind="kde")

plt.show()
