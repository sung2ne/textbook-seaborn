import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# colorblind 팔레트 적용
sns.set_theme(palette="colorblind")

sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    style="species"    # 색 외에 마커 모양도 다르게
)
plt.title("색맹 친화 팔레트 + 마커 모양 구분")
plt.show()
