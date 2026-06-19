import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins").dropna()

sns.set_theme(style="ticks")
fig, ax = plt.subplots(figsize=(10, 7))

sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="body_mass_g",
    hue="species",
    palette="colorblind",
    style="species",
    ax=ax,
    alpha=0.6
)

# 각 종의 평균값에 주석 달기
species_means = penguins.groupby("species")[["bill_length_mm", "body_mass_g"]].mean()

for species, row in species_means.iterrows():
    ax.annotate(
        text=f"{species}\n평균",
        xy=(row["bill_length_mm"], row["body_mass_g"]),
        xytext=(row["bill_length_mm"] + 1, row["body_mass_g"] + 150),
        fontsize=9,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="gray", alpha=0.7),
        arrowprops=dict(arrowstyle="->", color="gray", lw=1)
    )

ax.set_title("종별 부리 길이와 몸무게 (평균 표시)")
plt.show()
