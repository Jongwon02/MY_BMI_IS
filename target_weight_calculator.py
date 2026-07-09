"""목표 체중과 감량/증량 체중을 계산하는 모듈."""
from __future__ import annotations

from dataclasses import dataclass

from classifier import BMICategory

# 정상 범위 경계 BMI
NORMAL_UPPER_BMI = 22.9  # 정상 범위 상한(감량 목표 기준)
NORMAL_LOWER_BMI = 18.5  # 정상 범위 하한(증량 목표 기준)


@dataclass
class TargetInfo:
    """목표 체중 계산 결과.

    target_weight: 목표 체중(kg). 정상인 경우 현재 몸무게와 동일하게 둔다.
    weight_diff:   목표까지의 체중 변화량(kg).
                   양수 = 감량 필요, 음수 = 증량 필요, 0 = 조정 불필요.
    """

    target_weight: float
    weight_diff: float


def calculate_target(height_cm: float, weight_kg: float,
                     category: BMICategory) -> TargetInfo:
    """카테고리에 따라 목표 체중과 필요한 체중 변화량을 계산한다.

    - 과체중/비만/고도비만: 정상 상한(BMI 22.9) 기준 목표 체중, 감량량(양수).
    - 저체중:               정상 하한(BMI 18.5) 기준 목표 체중, 증량량(음수).
    - 정상:                 조정 불필요(weight_diff = 0).
    """
    height_m = height_cm / 100

    if category is BMICategory.NORMAL:
        return TargetInfo(target_weight=round(weight_kg, 1), weight_diff=0.0)

    if category is BMICategory.UNDERWEIGHT:
        target = NORMAL_LOWER_BMI * (height_m ** 2)
    else:  # 과체중 / 비만 / 고도비만
        target = NORMAL_UPPER_BMI * (height_m ** 2)

    target = round(target, 1)
    weight_diff = round(weight_kg - target, 1)
    return TargetInfo(target_weight=target, weight_diff=weight_diff)
