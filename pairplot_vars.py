import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# 부리 길이와 부리 깊이, 몸무게만 선택
sns.pairplot(
    penguins,
    hue="species",
    vars=["bill_length_mm", "bill_depth_mm", "body_mass_g"]
)

plt.show()
