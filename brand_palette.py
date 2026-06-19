import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# 브랜드 색상 정의
BRAND_COLORS = {
    "primary": "#005BAC",    # 파랑
    "secondary": "#F4801A",  # 주황
    "accent": "#00A86B",     # 초록
    "neutral": "#6C757D",    # 회색
}

# 색 이름 기준으로 정렬된 팔레트 생성
brand_palette = sns.color_palette(list(BRAND_COLORS.values()))

# 팔레트 미리보기
sns.palplot(brand_palette)
plt.title("브랜드 팔레트")
plt.show()

# 전역 팔레트로 설정
sns.set_palette(brand_palette)

# 차트에 자동 적용됨
sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    style="species"
)
plt.title("브랜드 팔레트 적용")
plt.show()
