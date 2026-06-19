import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# 기본 pairplot: 수치형 변수 4개의 모든 쌍을 그립니다
sns.pairplot(penguins)

plt.show()
