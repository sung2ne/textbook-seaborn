import seaborn as sns
import matplotlib.pyplot as plt

# 발산형 팔레트 미리보기
div_palettes = ["coolwarm", "RdBu", "icefire", "vlag", "RdYlBu"]

fig, axes = plt.subplots(len(div_palettes), 1, figsize=(10, len(div_palettes) * 0.8))

for ax, name in zip(axes, div_palettes):
    palette = sns.color_palette(name, n_colors=10)
    ax.imshow([palette], aspect="auto")
    ax.axis("off")
    ax.set_title(name, loc="left", fontsize=10)

plt.suptitle("발산형 팔레트", y=1.02)
plt.tight_layout()
plt.show()
