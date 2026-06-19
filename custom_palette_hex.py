import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# HEX 코드로 직접 팔레트 생성
custom_palette = sns.color_palette(["#e74c3c", "#3498db", "#2ecc71"])

# 팔레트 미리보기
sns.palplot(custom_palette)
plt.title("HEX로 만든 커스텀 팔레트")
plt.show()

# 차트에 적용
sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    palette=custom_palette
)
plt.title("커스텀 팔레트 적용")
plt.show()
