"""Main application window for KiumToss.

The shell is intentionally structured around the design rules:
- one branch = one working intent,
- one window = one coherent context,
- same-type information stays together,
- timeframe, symbol, and provider are global standards,
- technique logic stays separate from indicator logic.

The layout is built to mirror the document architecture so that the UI and
the design docs can be reviewed together without translation.
"""

from __future__ import annotations

import tkinter as tk
from dataclasses import dataclass
from tkinter import ttk

from kiumtoss.chart.renderer import ChartRenderState, render_placeholder


@dataclass(frozen=True)
class Theme:
    """Central palette for the desktop shell."""

    bg: str = "#0d1117"
    panel: str = "#111827"
    panel_alt: str = "#161f2f"
    text: str = "#e5eefc"
    muted: str = "#9aa7ba"
    accent: str = "#2f6fed"
    line: str = "#243044"
    good: str = "#19A55A"
    warn: str = "#F28C28"
    dim: str = "#7A7A7A"
    danger: str = "#e05252"


class KiumTossWindow(tk.Tk):
    """Root application window."""

    def __init__(self) -> None:
        super().__init__()
        self.theme = Theme()
        self.state_data: ChartRenderState = render_placeholder()
        self.title("KiumToss")
        self.geometry("1560x980")
        self.minsize(1400, 860)
        self.configure(bg=self.theme.bg)
        self._configure_styles()
        self._build_layout()
        self.after(1000, self._refresh_clock)

    def _configure_styles(self) -> None:
        """Define a compact dark theme for all panes."""

        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TFrame", background=self.theme.bg)
        style.configure("Panel.TFrame", background=self.theme.panel)
        style.configure("AltPanel.TFrame", background=self.theme.panel_alt)
        style.configure("TLabel", background=self.theme.bg, foreground=self.theme.text)
        style.configure("Panel.TLabel", background=self.theme.panel, foreground=self.theme.text)
        style.configure("Muted.TLabel", background=self.theme.panel, foreground=self.theme.muted)
        style.configure("Title.TLabel", background=self.theme.panel, foreground=self.theme.text, font=("Malgun Gothic", 13, "bold"))
        style.configure("Section.TLabel", background=self.theme.panel, foreground=self.theme.text, font=("Malgun Gothic", 10, "bold"))
        style.configure("TButton", padding=6)
        style.configure("Accent.TButton", background=self.theme.accent, foreground="white")
        style.map("Accent.TButton", background=[("active", "#3c7bfd")])
        style.configure("Treeview", background=self.theme.panel, fieldbackground=self.theme.panel, foreground=self.theme.text, rowheight=28, bordercolor=self.theme.line)
        style.configure("Treeview.Heading", background=self.theme.panel_alt, foreground=self.theme.text)

    def _build_layout(self) -> None:
        """Assemble header, navigation panes, workspace, and audit trace."""

        header = ttk.Frame(self, style="Panel.TFrame", padding=(14, 10))
        header.pack(fill="x", padx=12, pady=(12, 8))
        self._build_header(header)

        body = ttk.Panedwindow(self, orient=tk.HORIZONTAL)
        body.pack(fill="both", expand=True, padx=12)

        self.left = self._branch_panel(body, "메인 트리", width=280)
        self.center = self._branch_panel(body, "작업 화면", width=880)
        self.right = self._branch_panel(body, "상태 / 판단", width=360)
        body.add(self.left, weight=1)
        body.add(self.center, weight=4)
        body.add(self.right, weight=2)

        self._build_left(self.left)
        self._build_center(self.center)
        self._build_right(self.right)

        bottom = ttk.Frame(self, style="Panel.TFrame", padding=10)
        bottom.pack(fill="x", padx=12, pady=(8, 12))
        self._build_bottom(bottom)

    def _branch_panel(self, parent: ttk.Panedwindow, title: str, width: int) -> ttk.Frame:
        frame = ttk.Frame(parent, style="Panel.TFrame", padding=10, width=width)
        ttk.Label(frame, text=title, style="Title.TLabel").pack(anchor="w", pady=(0, 10))
        return frame

    def _build_header(self, parent: ttk.Frame) -> None:
        left = ttk.Frame(parent, style="Panel.TFrame")
        left.pack(side="left", fill="x", expand=True)
        self.header_line = ttk.Label(left, text=self._header_text(), style="Panel.TLabel", font=("Malgun Gothic", 11, "bold"))
        self.header_line.pack(anchor="w")
        self.sub_line = ttk.Label(
            left,
            text="timeframe standard / provider visibility / latency policy / skip-store / structure propagation",
            style="Muted.TLabel",
        )
        self.sub_line.pack(anchor="w", pady=(4, 0))

        right = ttk.Frame(parent, style="Panel.TFrame")
        right.pack(side="right")
        ttk.Button(right, text="실행", style="Accent.TButton").pack(side="left", padx=4)
        ttk.Button(right, text="저장").pack(side="left", padx=4)
        ttk.Button(right, text="분석").pack(side="left", padx=4)

    def _header_text(self) -> str:
        s = self.state_data
        return f"[{s.provider}] {s.source_symbol} | {s.canonical_symbol} | {s.timeframe} | latency {s.latency_ms}ms | {s.latest_time}"

    def _build_left(self, parent: ttk.Frame) -> None:
        """Left pane as the branch router."""

        notebook = ttk.Notebook(parent)
        notebook.pack(fill="both", expand=True)
        self.nav_notebook = notebook

        tabs = [
            ("메인", ["시장 요약", "강세 / 약세", "관심 종목", "예측 요약"]),
            ("기본차트", ["기본 차트", "멀티 timeframe", "구조 해석", "기준봉 / 추세"]),
            ("기법", ["전통 기법", "자체 기법", "기법 조합", "기법 검증"]),
            ("분석", ["사전 분석", "매수 이유", "매도 이유", "사후 분석"]),
            ("저장", ["수집", "정규화", "이벤트", "검증"]),
            ("실시간 판단", ["실시간 예측", "지연 정책", "캐시", "스킵 저장", "알림"]),
            ("설정", ["공급자", "종목 맵핑", "timeframe", "색상", "성능"]),
        ]

        self.nav_buttons: dict[str, tk.Button] = {}
        self.center_tab_index = {
            "메인": 0,
            "기본차트": 1,
            "기법": 2,
            "분석": 3,
        }

        for title, items in tabs:
            tab = self._tree_tab(notebook, items, title)
            notebook.add(tab, text=title)

        ttk.Separator(parent).pack(fill="x", pady=10)
        ttk.Label(parent, text="브랜치 토글", style="Section.TLabel").pack(anchor="w")
        for label in ("기준봉", "추세", "피봇", "구조", "알림", "캐시"):
            ttk.Checkbutton(parent, text=label).pack(anchor="w", pady=1)

    def _tree_tab(self, notebook: ttk.Notebook, items: list[str], branch_name: str) -> ttk.Frame:
        frame = ttk.Frame(notebook, style="Panel.TFrame", padding=8)
        for item in items:
            btn = ttk.Button(frame, text=item, command=lambda name=branch_name: self._switch_center(name))
            btn.pack(fill="x", pady=3)
        return frame

    def _switch_center(self, branch_name: str) -> None:
        """Route the center workspace to the matching branch."""

        idx = self.center_tab_index.get(branch_name, 0)
        self.center_notebook.select(idx)
        self._sync_right_panel(branch_name)
        self._sync_bottom_trace(f"branch switch -> {branch_name}")

    def _build_center(self, parent: ttk.Frame) -> None:
        notebook = ttk.Notebook(parent)
        notebook.pack(fill="both", expand=True)
        self.center_notebook = notebook
        notebook.bind("<<NotebookTabChanged>>", self._on_center_changed)

        self.center_tabs: list[str] = []
        for label in ("Main", "Base Chart", "Techniques", "Analysis"):
            frame = ttk.Frame(notebook, style="Panel.TFrame")
            notebook.add(frame, text=label)
            self.center_tabs.append(label)

        self._build_main_view(notebook.nametowidget(notebook.tabs()[0]))
        self._build_chart_view(notebook.nametowidget(notebook.tabs()[1]))
        self._build_technique_view(notebook.nametowidget(notebook.tabs()[2]))
        self._build_analysis_view(notebook.nametowidget(notebook.tabs()[3]))

    def _build_main_view(self, parent: ttk.Frame) -> None:
        top = ttk.Frame(parent, style="AltPanel.TFrame", padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Main Summary Surface", style="Panel.TLabel").pack(anchor="w")
        ttk.Label(
            top,
            text="시장 전체 상태를 먼저 보여주고, 다음에 들어갈 브랜치를 제안한다.",
            style="Muted.TLabel",
        ).pack(anchor="w")

        grid = ttk.Frame(parent, style="Panel.TFrame")
        grid.pack(fill="both", expand=True, pady=10)
        grid.columnconfigure((0, 1), weight=1)
        grid.rowconfigure((0, 1), weight=1)

        cards = [
            ("시장 요약", "강세 / 약세 / 리스크"),
            ("예측", "상위 구조 기반 예측"),
            ("관심", "후보 / 체크리스트"),
            ("경보", "지연 / 변동 / 이벤트"),
        ]
        for idx, (title, body) in enumerate(cards):
            card = ttk.Frame(grid, style="AltPanel.TFrame", padding=10)
            card.grid(row=idx // 2, column=idx % 2, sticky="nsew", padx=6, pady=6)
            ttk.Label(card, text=title, style="Section.TLabel").pack(anchor="w")
            ttk.Label(card, text=body, style="Muted.TLabel").pack(anchor="w", pady=(3, 0))

    def _build_chart_view(self, parent: ttk.Frame) -> None:
        top = ttk.Frame(parent, style="AltPanel.TFrame", padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Base Chart Window", style="Panel.TLabel").pack(anchor="w")
        ttk.Label(
            top,
            text="상단은 상태, 중앙은 오버레이 차트, 우측은 예측/구조, 하단은 trace.",
            style="Muted.TLabel",
        ).pack(anchor="w")

        body = ttk.Frame(parent, style="Panel.TFrame")
        body.pack(fill="both", expand=True, pady=10)
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=4)
        body.columnconfigure(2, weight=1)

        left = ttk.Frame(body, style="AltPanel.TFrame", padding=8)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        ttk.Label(left, text="timeframe", style="Section.TLabel").pack(anchor="w")
        for tf in ("1t", "10t", "15t", "20t", "30t", "60t", "1s", "10s", "15s", "30s", "60s", "1m", "3m", "5m", "10m", "15m", "30m", "1h", "2h", "4h", "1d", "1w", "1M", "1Q", "1H", "1Y"):
            ttk.Checkbutton(left, text=tf).pack(anchor="w")

        center = ttk.Frame(body, style="AltPanel.TFrame", padding=8)
        center.grid(row=0, column=1, sticky="nsew")
        canvas = tk.Canvas(center, bg="#0b1220", highlightthickness=1, highlightbackground=self.theme.line, height=420)
        canvas.pack(fill="both", expand=True)
        self._draw_chart_mock(canvas)

        right = ttk.Frame(body, style="AltPanel.TFrame", padding=8)
        right.grid(row=0, column=2, sticky="nsew", padx=(6, 0))
        ttk.Label(right, text="Prediction", style="Section.TLabel").pack(anchor="w")
        self.chart_prediction_rows = []
        for label, value in (("trend", "UP"), ("bias", "bullish"), ("structure", "breakout"), ("signal", "watch")):
            row = ttk.Frame(right, style="AltPanel.TFrame")
            row.pack(fill="x", pady=4)
            ttk.Label(row, text=label, style="Muted.TLabel", width=10).pack(side="left")
            value_label = ttk.Label(row, text=value, style="Panel.TLabel")
            value_label.pack(side="left")
            self.chart_prediction_rows.append((label, value_label))

    def _build_technique_view(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="Technique workspace", style="Section.TLabel").pack(anchor="w", padx=10, pady=(10, 0))
        ttk.Label(
            parent,
            text="전통 기법 / 자체 기법 / 조합 / 검증을 분리해서 관리한다.",
            style="Muted.TLabel",
        ).pack(anchor="w", padx=10, pady=(0, 8))

        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True, padx=8, pady=8)

        specs = {
            "전통 기법": ["추세 추종", "이동평균", "돌파", "반전"],
            "자체 기법": ["기준봉 모델", "상위구조 전파", "구간 판정", "개인 규칙"],
            "기법 조합": ["조건 결합", "우선순위", "충돌 처리", "필터링"],
            "기법 검증": ["백테스트", "워크포워드", "리플레이", "개선 로그"],
        }

        for title, items in specs.items():
            tab = ttk.Frame(nb, style="Panel.TFrame")
            ttk.Label(tab, text=title, style="Title.TLabel").pack(anchor="w", pady=(8, 8), padx=8)
            ttk.Label(tab, text="정의 / 조건 / 적용 / 검증 / 개선", style="Muted.TLabel").pack(anchor="w", padx=8)
            for item in items:
                ttk.Checkbutton(tab, text=item).pack(anchor="w", padx=8, pady=1)
            nb.add(tab, text=title)

    def _build_analysis_view(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="Analysis workspace", style="Section.TLabel").pack(anchor="w", padx=10, pady=(10, 0))
        ttk.Label(
            parent,
            text="사전 분석 -> 매수 이유 -> 매도 이유 -> 사후 분석 -> 개선 로그",
            style="Muted.TLabel",
        ).pack(anchor="w", padx=10, pady=(0, 8))

        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True, padx=8, pady=8)

        specs = {
            "사전 분석": ["시장 구조", "종목 구조", "리스크", "진입 전 체크"],
            "매수 이유": ["왜 들어갔는가", "어떤 조건이 맞았는가", "기준봉 / 구조 / 기법"],
            "매도 이유": ["왜 나왔는가", "손절 / 익절 / 신호 변화", "예외 처리"],
            "사후 분석": ["결과", "오차", "유지 요소", "수정 요소"],
            "개선 로그": ["버전", "변경 내용", "검증 방식", "재현성"],
        }

        for title, items in specs.items():
            tab = ttk.Frame(nb, style="Panel.TFrame")
            ttk.Label(tab, text=title, style="Title.TLabel").pack(anchor="w", pady=(8, 8), padx=8)
            ttk.Label(tab, text="차트 근거 / 신호 근거 / 결과 / 개선 연결", style="Muted.TLabel").pack(anchor="w", padx=8)
            for item in items:
                ttk.Checkbutton(tab, text=item).pack(anchor="w", padx=8, pady=1)
            nb.add(tab, text=title)

    def _draw_chart_mock(self, canvas: tk.Canvas) -> None:
        """Placeholder overlay until the real engine is connected."""

        width = 1140
        height = 400
        canvas.delete("all")
        for x in range(0, width, 80):
            canvas.create_line(x, 0, x, height, fill="#172235")
        for y in range(0, height, 60):
            canvas.create_line(0, y, width, y, fill="#172235")
        canvas.create_text(18, 20, anchor="w", fill=self.theme.text, font=("Consolas", 11, "bold"), text="Multi-Timeframe Overlay")
        canvas.create_line(40, 280, 140, 240, 240, 260, 340, 190, 440, 210, 540, 150, 640, 180, 740, 120, 840, 160, fill=self.theme.good, width=3)
        canvas.create_line(40, 260, 140, 220, 240, 240, 340, 170, 440, 185, 540, 130, 640, 155, 740, 95, 840, 135, fill=self.theme.warn, width=2, dash=(5, 4))
        canvas.create_line(40, 300, 140, 280, 240, 290, 340, 260, 440, 275, 540, 245, 640, 260, 740, 220, 840, 250, fill="#4ea1ff", width=2)
        canvas.create_rectangle(520, 80, 860, 110, outline=self.theme.good, width=2)
        canvas.create_text(690, 95, fill=self.theme.good, text="상위 기준봉", font=("Malgun Gothic", 10, "bold"))
        canvas.create_line(200, 120, 800, 120, fill=self.theme.warn, width=2)
        canvas.create_text(810, 120, anchor="w", fill=self.theme.warn, text="Pivot", font=("Malgun Gothic", 10, "bold"))

    def _build_right(self, parent: ttk.Frame) -> None:
        self.right_status = ttk.Frame(parent, style="AltPanel.TFrame", padding=10)
        self.right_status.pack(fill="x")
        ttk.Label(self.right_status, text="Realtime Status", style="Section.TLabel").pack(anchor="w")

        self.right_values: dict[str, ttk.Label] = {}
        rows = (
            ("signal", self.state_data.signal),
            ("signal_color", self.state_data.signal_color),
            ("indicator_state", self.state_data.indicator_state),
            ("level_state", self.state_data.level_state),
            ("latency", f"{self.state_data.latency_ms} ms"),
        )
        for key, value in rows:
            row = ttk.Frame(self.right_status, style="AltPanel.TFrame")
            row.pack(fill="x", pady=3)
            ttk.Label(row, text=key, style="Muted.TLabel", width=14).pack(side="left")
            label = ttk.Label(row, text=value, style="Panel.TLabel")
            label.pack(side="left")
            self.right_values[key] = label

        ttk.Separator(parent).pack(fill="x", pady=10)
        self.right_detail = ttk.Frame(parent, style="AltPanel.TFrame", padding=8)
        self.right_detail.pack(fill="both", expand=True)
        self.right_detail_title = ttk.Label(self.right_detail, text="Branch Detail", style="Section.TLabel")
        self.right_detail_title.pack(anchor="w")
        self.right_detail_body = ttk.Label(self.right_detail, text="브랜치를 선택하면 이 영역이 설명 패널로 바뀐다.", style="Muted.TLabel", wraplength=300, justify="left")
        self.right_detail_body.pack(anchor="w", pady=(3, 0))

        self.right_cases = ttk.Frame(parent, style="AltPanel.TFrame", padding=8)
        self.right_cases.pack(fill="x", pady=4)
        for title, body in (
            ("매수 이유", "상위 구조 / 기준봉 / 기법 조합"),
            ("매도 이유", "구조 변화 / 손절 / 익절"),
            ("사후 분석", "진입-청산-개선 연결"),
        ):
            box = ttk.Frame(self.right_cases, style="AltPanel.TFrame", padding=6)
            box.pack(fill="x", pady=4)
            ttk.Label(box, text=title, style="Section.TLabel").pack(anchor="w")
            ttk.Label(box, text=body, style="Muted.TLabel", wraplength=290, justify="left").pack(anchor="w", pady=(3, 0))

    def _build_bottom(self, parent: ttk.Frame) -> None:
        """Audit trace for ingestion, storage, latency, and analysis."""

        cols = ("kind", "detail", "state")
        tree = ttk.Treeview(parent, columns=cols, show="headings", height=5)
        for col, text, width in (("kind", "구분", 120), ("detail", "내용", 1050), ("state", "상태", 120)):
            tree.heading(col, text=text)
            tree.column(col, width=width, anchor="w")
        rows = [
            ("수집", "Kiwoom / Upbit / Binance feed ready", "OK"),
            ("저장", "raw / normalized / research 분리", "OK"),
            ("지연", "latency 42ms", "OK"),
            ("분석", "walk-forward / shadow test / improvement log", "READY"),
        ]
        for row in rows:
            tree.insert("", "end", values=row)
        tree.pack(fill="both", expand=True)
        self.tree = tree

    def _sync_right_panel(self, branch_name: str) -> None:
        """Update the right detail panel to match the selected branch."""

        branch_text = {
            "메인": "시장 전체 상태와 다음 이동 경로를 보여주는 요약 브랜치다.",
            "기본차트": "멀티 timeframe 오버레이와 상위 구조 전파를 확인하는 브랜치다.",
            "기법": "전통 기법과 자체 기법을 분리해서 검증하는 브랜치다.",
            "분석": "매수 이유, 매도 이유, 사후 분석을 기록하는 브랜치다.",
        }.get(branch_name, "선택한 브랜치의 세부 설명을 이 영역에 표시한다.")
        self.right_detail_title.configure(text=f"Branch Detail: {branch_name}")
        self.right_detail_body.configure(text=branch_text)

    def _sync_bottom_trace(self, message: str) -> None:
        """Append a light trace row for branch movement or status changes."""

        self.tree.insert("", 0, values=("trace", message, "INFO"))

    def _on_center_changed(self, _event: tk.Event) -> None:
        idx = self.center_notebook.index(self.center_notebook.select())
        name = self.center_tabs[idx]
        self._sync_right_panel(name)
        self._sync_bottom_trace(f"center tab -> {name}")

    def _refresh_clock(self) -> None:
        """Update live header text."""

        self.header_line.configure(text=self._header_text())
        self.after(1000, self._refresh_clock)


def launch() -> dict[str, str]:
    """Package entry point."""

    app = KiumTossWindow()
    app.mainloop()
    return {"status": "ui-launched"}
