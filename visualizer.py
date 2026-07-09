"""BMI 게이지(막대) 차트 생성 모듈."""
from __future__ import annotations

import matplotlib
import matplotlib.pyplot as plt
from matplotlib import font_manager

from classifier import BMICategory
from result import BMIResult

# 게이지에 그릴 구간 경계. 시작(15)과 끝(40)은 표시용 여유 값이다.
_SEGMENTS = [
    (15.0, 18.5, BMICategory.UNDERWEIGHT),
    (18.5, 23.0, BMICategory.NORMAL),
    (23.0, 25.0, BMICategory.OVERWEIGHT),
    (25.0, 30.0, BMICategory.OBESE),
    (30.0, 40.0, BMICategory.SEVERELY_OBESE),
]
_GAUGE_MIN = _SEGMENTS[0][0]
_GAUGE_MAX = _SEGMENTS[-1][1]


def _configure_korean_font() -> None:
    """한글이 깨지지 않도록 시스템에 있는 한글 폰트를 설정한다."""
    for name in ("Malgun Gothic", "AppleGothic", "NanumGothic"):
        if any(f.name == name for f in font_manager.fontManager.ttflist):
            matplotlib.rcParams["font.family"] = name
            break
    matplotlib.rcParams["axes.unicode_minus"] = False


def build_figure(result: BMIResult):
    """BMI 결과를 가로형 게이지 차트 Figure로 만들어 반환한다.

    화면 표시나 저장 없이 Figure만 생성하므로, GUI 임베드 등에 재사용할 수 있다.
    """
    _configure_korean_font()

    fig, ax = plt.subplots(figsize=(10, 3.2))

    # 1) 5개 구간 막대
    bar_bottom, bar_height = 0.0, 1.0
    for start, end, category in _SEGMENTS:
        ax.barh(
            y=bar_bottom, width=end - start, left=start, height=bar_height,
            color=category.color, edgecolor="white", align="edge",
        )
        ax.text(
            (start + end) / 2, bar_bottom + bar_height / 2, category.label,
            ha="center", va="center", color="white", fontsize=10,
            fontweight="bold",
        )

    # 2) 사용자 BMI 위치 마커 (게이지 범위를 벗어나면 양 끝으로 고정)
    marker_x = min(max(result.bmi, _GAUGE_MIN), _GAUGE_MAX)
    ax.annotate(
        f"나: {result.bmi:.1f}",
        xy=(marker_x, bar_bottom + bar_height),
        xytext=(marker_x, bar_bottom + bar_height + 0.7),
        ha="center", fontsize=11, fontweight="bold",
        arrowprops=dict(facecolor="black", width=2, headwidth=10, shrink=0.05),
    )

    # 3) 구간 경계 눈금
    ticks = [15, 18.5, 23, 25, 30, 40]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:g}" for t in ticks], fontsize=9)

    # 4) 축/제목/설명 텍스트 정리
    ax.set_xlim(_GAUGE_MIN, _GAUGE_MAX)
    ax.set_ylim(0, bar_bottom + bar_height + 1.5)
    ax.set_yticks([])
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)

    ax.set_title(
        f"BMI {result.bmi:.1f}  ·  {result.category.label}",
        fontsize=15, fontweight="bold", pad=14,
    )
    fig.text(0.5, 0.02, result.advice(), ha="center", fontsize=10.5)

    fig.tight_layout(rect=(0, 0.06, 1, 1))
    return fig


def draw_gauge(result: BMIResult, save_path: str | None = None,
               show: bool = True) -> None:
    """BMI 결과를 게이지 차트로 그린다(콘솔/CLI 용).

    save_path가 주어지면 파일로 저장하고, show가 True면 화면에 표시한다.
    """
    fig = build_figure(result)

    if save_path:
        fig.savefig(save_path, dpi=120, bbox_inches="tight")
        print(f"그래프를 저장했습니다: {save_path}")
    if show:
        plt.show()
    plt.close(fig)
