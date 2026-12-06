# @lat: [[stack#시각화]]
"""블로그 그림의 공통 스타일."""
from pathlib import Path

import matplotlib as mpl
from matplotlib import font_manager

FONT_DIR = Path(__file__).resolve().parents[2] / "assets" / "fonts"


def use_style():
    """Pretendard 글꼴과 공통 rcParams를 적용한다. 글 첫 코드 셀에서 한 번 부른다."""
    for f in FONT_DIR.glob("*.otf"):
        font_manager.fontManager.addfont(str(f))
    mpl.rcParams.update({
        "font.family": "Pretendard",
        "axes.unicode_minus": False,  # 한글 글꼴에서 마이너스 기호가 깨지지 않게
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 150,
        "savefig.bbox": "tight",
    })


def credit(fig, text):
    """그림 오른쪽 아래에 데이터 출처를 적는다."""
    fig.text(0.99, 0.01, text, ha="right", va="bottom", fontsize=7, color="0.5")
