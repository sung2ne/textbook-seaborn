import seaborn as sns
import matplotlib.pyplot as plt

# 팔레트 생성: n_colors로 색 개수 지정
palette = sns.color_palette("Set2", n_colors=5)
print(type(palette))       # <class 'seaborn.palettes._ColorPalette'>
print(palette[:2])         # 첫 두 색의 RGB 튜플

# 팔레트 미리보기
sns.palplot(palette)
plt.title("Set2 팔레트 (5색)")
plt.show()
