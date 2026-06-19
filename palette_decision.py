import seaborn as sns
import matplotlib.pyplot as plt

# 데이터 유형에 따른 팔레트 선택 가이드
decision_guide = {
    "범주형 (순서 없음)": ["colorblind", "Set2", "tab10"],
    "순차형 (낮음→높음)": ["viridis", "rocket", "Blues"],
    "발산형 (기준점 중심)": ["coolwarm", "RdBu", "icefire"],
    "브랜드/커스텀": ["직접 지정 (다음 절 참고)"]
}

for dtype, palettes in decision_guide.items():
    print(f"[{dtype}]")
    for p in palettes:
        print(f"  - {p}")
    print()
