"""키/몸무게 입력 및 유효성 검증 모듈."""
from __future__ import annotations

# 상식적인 입력 허용 범위 (경계 포함)
HEIGHT_MIN, HEIGHT_MAX = 50.0, 250.0   # cm
WEIGHT_MIN, WEIGHT_MAX = 10.0, 300.0   # kg


class InputError(ValueError):
    """입력 유효성 검증 실패 예외."""


def _validate(value_str: str, name: str, low: float, high: float,
              unit: str) -> float:
    """문자열을 실수로 변환하고 허용 범위를 검증한다.

    실패 시 InputError를 발생시킨다.
    """
    try:
        value = float(value_str.strip())
    except (ValueError, AttributeError):
        raise InputError(f"{name}은(는) 숫자로 입력해야 합니다: '{value_str}'")

    if value <= 0:
        raise InputError(f"{name}은(는) 0보다 커야 합니다: {value}{unit}")

    if not (low <= value <= high):
        raise InputError(
            f"{name} 값이 비정상적입니다: {value}{unit} "
            f"(허용 범위 {low:g}~{high:g}{unit})"
        )
    return value


def validate_height(value_str: str) -> float:
    """키(cm) 문자열을 검증해 실수로 반환한다."""
    return _validate(value_str, "키", HEIGHT_MIN, HEIGHT_MAX, "cm")


def validate_weight(value_str: str) -> float:
    """몸무게(kg) 문자열을 검증해 실수로 반환한다."""
    return _validate(value_str, "몸무게", WEIGHT_MIN, WEIGHT_MAX, "kg")


def _prompt(message: str, validator) -> float:
    """검증에 성공할 때까지 반복 입력받는다."""
    while True:
        raw = input(message)
        try:
            return validator(raw)
        except InputError as exc:
            print(f"  [입력 오류] {exc}\n")


def get_height() -> float:
    """키(cm)를 반복 입력받아 유효한 값을 반환한다."""
    return _prompt("키를 입력하세요 (cm): ", validate_height)


def get_weight() -> float:
    """몸무게(kg)를 반복 입력받아 유효한 값을 반환한다."""
    return _prompt("몸무게를 입력하세요 (kg): ", validate_weight)
