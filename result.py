"""BMI 계산 결과를 담는 dataclass 모듈."""
from __future__ import annotations

from dataclasses import dataclass

from classifier import BMICategory


@dataclass
class BMIResult:
    """BMI 계산 전 과정의 결과를 담는 객체.

    height:        키(cm)
    weight:        몸무게(kg)
    bmi:           계산된 BMI (소수점 1자리)
    category:      비만도 카테고리
    target_weight: 목표 체중(kg)
    weight_diff:   목표까지의 체중 변화량(kg). 양수=감량, 음수=증량, 0=불필요
    """

    height: float
    weight: float
    bmi: float
    category: BMICategory
    target_weight: float
    weight_diff: float

    def advice(self) -> str:
        """감량/증량 안내 문구를 반환한다."""
        if self.weight_diff == 0:
            return "정상 범위입니다. 감량/증량이 필요 없습니다."
        if self.weight_diff > 0:
            return (f"정상 범위(BMI 22.9)까지 {self.weight_diff:.1f}kg 감량이 "
                    f"필요합니다. (목표 체중 {self.target_weight:.1f}kg)")
        return (f"정상 범위(BMI 18.5)까지 {abs(self.weight_diff):.1f}kg 증량이 "
                f"필요합니다. (목표 체중 {self.target_weight:.1f}kg)")
