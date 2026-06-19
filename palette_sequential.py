import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 순차형 팔레트 미리보기
seq_palettes = ["Blues", "viridis", "rocket", "mako", "flare", "crest"]

fig, axes = plt.subplots(len(seq_palettes), 1, figsize=(10, len(seq_palettes) * 0.8))

for ax, name in zip(axes, seq_palettes):
    palette = sns.color_palette(name, n_colors=10, as_cmap=False)
    ax.imshow([palette], aspect="auto")
    ax.axis("off")
    ax.set_title(name, loc="left", fontsize=10)

plt.suptitle("순차형 팔레트", y=1.02)
plt.tight_layout()
plt.show()
