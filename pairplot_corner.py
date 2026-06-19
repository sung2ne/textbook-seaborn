import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# corner=True: 아래 삼각형 + 대각선만 그립니다
sns.pairplot(
    penguins,
    hue="species",
    corner=True,
    diag_kind="kde"
)

plt.show()
