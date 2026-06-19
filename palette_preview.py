import seaborn as sns

# 방법 1: palplot
palette = sns.color_palette("Set2", n_colors=6)
sns.palplot(palette)

# 방법 2: Jupyter에서 직접 출력
palette  # 셀에 이 줄만 있으면 색상 스워치가 표시됩니다

# 방법 3: 팔레트의 RGB 값 확인
for i, color in enumerate(palette):
    print(f"색 {i+1}: RGB = {tuple(round(c, 3) for c in color)}")
