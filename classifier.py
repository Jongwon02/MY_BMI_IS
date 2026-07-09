"""BMI 값을 받아 비만도 카테고리를 판정하는 모듈.

대한비만학회 기준 5단계 분류를 사용한다.
"""
from __future__ import annotations

from enum import Enum


class BMICategory(Enum):
    """대한비만학회 기준 비만도 5단계.

    각 멤버는 (표시명, 게이지 색상) 값을 가진다.
    """

    UNDERWEIGHT = ("저체중", "#3B82F6")   # 파랑
    NORMAL = ("정상", "#22C55E")          # 초록
    OVERWEIGHT = ("과체중", "#EAB308")    # 노랑
    OBESE = ("비만", "#F97316")           # 주황
    SEVERELY_OBESE = ("고도비만", "#EF4444")  # 빨강

    def __init__(self, label: str, color: str) -> None:
        self.label = label
        self.color = color

    @property
    def is_normal(self) -> bool:
        return self is BMICategory.NORMAL


def classify(bmi: float) -> BMICategory:
    """BMI 값을 받아 해당하는 카테고리를 반환한다.

    - 저체중:   BMI < 18.5
    - 정상:     18.5 <= BMI < 23
    - 과체중:   23 <= BMI < 25
    - 비만:     25 <= BMI < 30
    - 고도비만: BMI >= 30
    """
    if bmi < 18.5:
        return BMICategory.UNDERWEIGHT
    if bmi < 23:
        return BMICategory.NORMAL
    if bmi < 25:
        return BMICategory.OVERWEIGHT
    if bmi < 30:
        return BMICategory.OBESE
    return BMICategory.SEVERELY_OBESE
