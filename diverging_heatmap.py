import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins").dropna()
corr = penguins[["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]].corr()

# 커스텀 발산형 팔레트를 상관계수 히트맵에 적용
cmap = sns.diverging_palette(240, 10, as_cmap=True)

sns.heatmap(
    corr,
    cmap=cmap,
    center=0,
    annot=True,
    fmt=".2f",
    vmin=-1, vmax=1
)
plt.title("커스텀 발산형 팔레트 + 상관계수 히트맵")
plt.show()
