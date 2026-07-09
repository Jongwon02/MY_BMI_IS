"""BMI 계산 순수 함수 모듈."""
from __future__ import annotations


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    """키(cm)와 몸무게(kg)로 BMI를 계산해 소수점 1자리로 반올림해 반환한다.

    공식: BMI = 몸무게(kg) / (키(m))^2
    """
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)
