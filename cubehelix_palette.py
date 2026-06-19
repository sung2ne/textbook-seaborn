import seaborn as sns
import matplotlib.pyplot as plt

fig, axes = plt.subplots(3, 1, figsize=(10, 4))

# 기본 cubehelix
p1 = sns.cubehelix_palette(n_colors=8)
axes[0].imshow([p1], aspect="auto")
axes[0].set_title("cubehelix 기본")
axes[0].axis("off")

# 밝기 범위를 조정한 버전
p2 = sns.cubehelix_palette(n_colors=8, light=0.9, dark=0.1)
axes[1].imshow([p2], aspect="auto")
axes[1].set_title("cubehelix (밝기 범위 조정)")
axes[1].axis("off")

# 역방향
p3 = sns.cubehelix_palette(n_colors=8, reverse=True)
axes[2].imshow([p3], aspect="auto")
axes[2].set_title("cubehelix (역방향)")
axes[2].axis("off")

plt.tight_layout()
plt.show()
