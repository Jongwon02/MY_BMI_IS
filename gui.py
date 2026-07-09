"""BMI 계산 프로그램 GUI 버전 (Tkinter 팝업).

실행: python gui.py

키/몸무게를 입력창에 넣고 [계산하기]를 누르면 결과 요약과 함께
게이지 차트가 같은 창에 표시된다. 계산/분류/시각화 로직은 CLI 버전과 공유한다.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

import matplotlib

matplotlib.use("TkAgg")  # Tkinter 백엔드
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from input_handler import InputError, validate_height, validate_weight
from main import build_result
from visualizer import build_figure


class BMIApp:
    """BMI 계산기 GUI 메인 애플리케이션."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("BMI 계산기")
        self.root.geometry("880x620")
        self.root.minsize(760, 560)

        self._canvas: FigureCanvasTkAgg | None = None
        self._figure: Figure | None = None

        self._build_widgets()

    # ------------------------------------------------------------------ UI
    def _build_widgets(self) -> None:
        # 상단 입력 영역
        top = ttk.Frame(self.root, padding=16)
        top.pack(fill="x")

        title = ttk.Label(top, text="BMI 계산기", font=("Malgun Gothic", 18, "bold"))
        title.grid(row=0, column=0, columnspan=4, pady=(0, 12), sticky="w")

        ttk.Label(top, text="키 (cm)", font=("Malgun Gothic", 11)).grid(
            row=1, column=0, padx=(0, 6), sticky="w")
        self.height_var = tk.StringVar()
        self.height_entry = ttk.Entry(top, textvariable=self.height_var, width=12,
                                       font=("Malgun Gothic", 11))
        self.height_entry.grid(row=1, column=1, padx=(0, 20))

        ttk.Label(top, text="몸무게 (kg)", font=("Malgun Gothic", 11)).grid(
            row=1, column=2, padx=(0, 6), sticky="w")
        self.weight_var = tk.StringVar()
        self.weight_entry = ttk.Entry(top, textvariable=self.weight_var, width=12,
                                       font=("Malgun Gothic", 11))
        self.weight_entry.grid(row=1, column=3, padx=(0, 20))

        calc_btn = ttk.Button(top, text="계산하기", command=self.on_calculate)
        calc_btn.grid(row=1, column=4, padx=(0, 6))

        # Enter 키로도 계산되도록
        self.root.bind("<Return>", lambda _e: self.on_calculate())

        # 결과 요약 텍스트
        self.summary_var = tk.StringVar(value="키와 몸무게를 입력한 뒤 [계산하기]를 누르세요.")
        summary = ttk.Label(self.root, textvariable=self.summary_var,
                            font=("Malgun Gothic", 12), padding=(16, 4), anchor="w",
                            justify="left")
        summary.pack(fill="x")

        # 그래프가 들어갈 영역
        self.chart_frame = ttk.Frame(self.root, padding=(12, 4))
        self.chart_frame.pack(fill="both", expand=True)

        self.height_entry.focus_set()

    # -------------------------------------------------------------- 동작
    def on_calculate(self) -> None:
        """입력을 검증하고 결과 요약 + 게이지 차트를 갱신한다."""
        try:
            height = validate_height(self.height_var.get())
            weight = validate_weight(self.weight_var.get())
        except InputError as exc:
            messagebox.showerror("입력 오류", str(exc))
            return

        result = build_result(height, weight)

        self.summary_var.set(
            f"BMI {result.bmi:.1f}  ·  {result.category.label}    "
            f"(키 {result.height:.0f}cm / 몸무게 {result.weight:.1f}kg)\n"
            f"{result.advice()}"
        )
        self._render_chart(result)

    def _render_chart(self, result) -> None:
        """이전 차트를 정리하고 새 게이지 차트를 임베드한다."""
        # 이전 캔버스/피규어 정리 (메모리 누수 방지)
        if self._canvas is not None:
            self._canvas.get_tk_widget().destroy()
        if self._figure is not None:
            plt.close(self._figure)

        self._figure = build_figure(result)
        self._canvas = FigureCanvasTkAgg(self._figure, master=self.chart_frame)
        self._canvas.draw()
        self._canvas.get_tk_widget().pack(fill="both", expand=True)


def main() -> None:
    root = tk.Tk()
    BMIApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
