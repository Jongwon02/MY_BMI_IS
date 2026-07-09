"""BMI 계산 프로그램 전체 흐름 제어 모듈.

실행: python main.py
"""
from __future__ import annotations

import input_handler
from bmi_calculator import calculate_bmi
from classifier import classify
from result import BMIResult
from target_weight_calculator import calculate_target
from visualizer import draw_gauge


def build_result(height: float, weight: float) -> BMIResult:
    """키/몸무게로부터 BMIResult 객체를 조립한다."""
    bmi = calculate_bmi(height, weight)
    category = classify(bmi)
    target = calculate_target(height, weight, category)
    return BMIResult(
        height=height,
        weight=weight,
        bmi=bmi,
        category=category,
        target_weight=target.target_weight,
        weight_diff=target.weight_diff,
    )


def print_report(result: BMIResult) -> None:
    """계산 결과를 콘솔에 요약 출력한다."""
    print("\n" + "=" * 40)
    print("           BMI 측정 결과")
    print("=" * 40)
    print(f" 키          : {result.height:.1f} cm")
    print(f" 몸무게      : {result.weight:.1f} kg")
    print(f" BMI         : {result.bmi:.1f}")
    print(f" 비만도      : {result.category.label}")
    print(f" 목표 체중   : {result.target_weight:.1f} kg")
    print("-" * 40)
    print(f" {result.advice()}")
    print("=" * 40 + "\n")


def main() -> None:
    print("=== BMI 계산 프로그램 ===\n")
    height = input_handler.get_height()
    weight = input_handler.get_weight()

    result = build_result(height, weight)
    print_report(result)

    try:
        draw_gauge(result, save_path="bmi_result.png", show=True)
    except Exception as exc:  # 그래프 실패가 프로그램 전체를 막지 않도록
        print(f"[경고] 그래프 생성 중 문제가 발생했습니다: {exc}")


if __name__ == "__main__":
    main()
