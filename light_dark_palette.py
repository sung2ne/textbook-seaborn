import seaborn as sns
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 1, figsize=(10, 3))

# 밝은 버전: 흰색 → 기준 색
light = sns.light_palette("seagreen", n_colors=8)
axes[0].imshow([light], aspect="auto")
axes[0].set_title("light_palette('seagreen')")
axes[0].axis("off")

# 어두운 버전: 검정 → 기준 색
dark = sns.dark_palette("purple", n_colors=8)
axes[1].imshow([dark], aspect="auto")
axes[1].set_title("dark_palette('purple')")
axes[1].axis("off")

plt.tight_layout()
plt.show()
