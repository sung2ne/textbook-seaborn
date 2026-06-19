import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# hue로 종별 색상 구분
sns.jointplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species"
)

plt.show()
