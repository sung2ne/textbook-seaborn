import seaborn as sns
import matplotlib.pyplot as plt

# 주요 범주형 팔레트 미리보기
palettes = ["deep", "muted", "pastel", "bright", "dark", "colorblind", "Set2", "tab10"]

fig, axes = plt.subplots(len(palettes), 1, figsize=(10, len(palettes) * 0.8))

for ax, name in zip(axes, palettes):
    palette = sns.color_palette(name, n_colors=8)
    ax.imshow([palette], aspect="auto")
    ax.axis("off")
    ax.set_title(name, loc="left", fontsize=10)

plt.suptitle("범주형 팔레트", y=1.02)
plt.tight_layout()
plt.show()
