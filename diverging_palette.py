import seaborn as sns
import matplotlib.pyplot as plt

# h_neg: 음수 방향 색 (색상환 각도)
# h_pos: 양수 방향 색 (색상환 각도)
# s: 채도, l: 밝기
fig, axes = plt.subplots(3, 1, figsize=(10, 4))

# 파랑(240) - 빨강(10)
p1 = sns.diverging_palette(240, 10, n=10)
axes[0].imshow([p1], aspect="auto")
axes[0].set_title("diverging_palette(240, 10): 파랑-빨강")
axes[0].axis("off")

# 초록(130) - 보라(275)
p2 = sns.diverging_palette(130, 275, s=60, n=10)
axes[1].imshow([p2], aspect="auto")
axes[1].set_title("diverging_palette(130, 275): 초록-보라")
axes[1].axis("off")

# sep 파라미터로 중앙 여백 만들기
p3 = sns.diverging_palette(240, 10, n=10, sep=20)
axes[2].imshow([p3], aspect="auto")
axes[2].set_title("diverging_palette(240, 10, sep=20): 중앙 여백")
axes[2].axis("off")

plt.tight_layout()
plt.show()
