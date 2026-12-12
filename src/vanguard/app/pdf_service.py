"""Diagnostic PDF Report Service for VANGUARD Stage 5.

Generates a multi-page, A4 aerospace engineering diagnostic dossier using
ReportLab, combining frozen Phase 7 XGBoost point RUL predictions, Phase 8.2
conformal uncertainty intervals, causally isolated engine telemetry and
statistical analytics (<= selected_cycle), and full research governance notices.
"""

from __future__ import annotations

from datetime import datetime, timezone
import io
from typing import Any, Sequence

import matplotlib.figure
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from vanguard.app.analytics_service import (
    DEFAULT_ANALYTICS_SENSORS,
    SENSOR_METADATA,
    compute_correlation_matrix,
    compute_rolling_statistics,
    compute_sensor_summary,
    get_informative_sensors,
    slice_causal_trajectory,
)
from vanguard.app.charts import (
    create_conformal_gauge_figure,
    create_correlation_heatmap_figure,
    create_replay_trajectory_figure,
    create_rolling_sensor_figure,
    create_sensor_trends_figure,
)
from vanguard.app.inference import PredictionResult
from vanguard.config import CYCLE_COLUMN, ID_COLUMN

# Mandatory Governance Notice (Verbatim)
REPORT_PROTOTYPE_DISCLAIMER = (
    "VANGUARD is a research and educational predictive-maintenance prototype "
    "evaluated using NASA C-MAPSS FD001 simulated turbofan degradation data. "
    "Its outputs are not certified maintenance recommendations and must not be "
    "used for operational airworthiness decisions."
)

# Aerospace Print- & Grayscale-Safe Palette
NAVY_DARK = colors.HexColor("#0F2942")
SLATE_ACCENT = colors.HexColor("#1E3A5F")
STEEL_BLUE = colors.HexColor("#1D4ED8")
ICE_TINT = colors.HexColor("#F1F5F9")
ALT_ROW_BG = colors.HexColor("#F8FAFC")
BORDER_GRAY = colors.HexColor("#CBD5E1")
BORDER_DARK = colors.HexColor("#334155")
TEXT_DARK = colors.HexColor("#0F172A")
TEXT_MUTED = colors.HexColor("#475569")
AMBER_BG = colors.HexColor("#FEF3C7")
AMBER_BORDER = colors.HexColor("#B45309")
WHITE = colors.white

# A4 Page Geometry (210mm x 297mm)
PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN_LEFT = 18 * mm
MARGIN_RIGHT = 18 * mm
MARGIN_TOP = 24 * mm
MARGIN_BOTTOM = 20 * mm
CONTENT_WIDTH = PAGE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT


def _winansi_safe(text: Any) -> str:
    """Sanitize strings for built-in ReportLab WinAnsi fonts without missing-glyph boxes."""
    s = str(text)
    replacements = {
        "\u0394": "Delta ",
        "\u03c3": "sigma",
        "\u2264": "<=",
        "\u2265": ">=",
        "\u2194": "<->",
        "\u2014": "--",
        "\u2013": "-",
        "\u00b0": "deg",
    }
    for src, dst in replacements.items():
        s = s.replace(src, dst)
    # Strip any remaining non-Latin-1 characters defensively
    return s.encode("latin-1", errors="replace").decode("latin-1")


def _xml_escape(text: Any) -> str:
    """Escape XML special characters before wrapping inside ReportLab Paragraphs."""
    safe = _winansi_safe(text)
    return (
        safe.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


class _NumberedCanvas(canvas.Canvas):
    """Two-pass canvas adding reusable aerospace header/footer and exact Page X of Y."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self._engine_id = kwargs.pop("engine_id", 0)
        self._selected_cycle = kwargs.pop("selected_cycle", 0)
        super().__init__(*args, **kwargs)
        self._saved_page_states: list[dict[str, Any]] = []

    def showPage(self) -> None:
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self) -> None:
        total_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_header_footer(total_pages)
            super().showPage()
        super().save()

    def _draw_header_footer(self, total_pages: int) -> None:
        page_num = self._pageNumber
        self.saveState()

        # Top header bar & rule
        header_y = PAGE_HEIGHT - 14 * mm
        self.setStrokeColor(NAVY_DARK)
        self.setLineWidth(1.5)
        self.line(MARGIN_LEFT, header_y - 3 * mm, PAGE_WIDTH - MARGIN_RIGHT, header_y - 3 * mm)

        self.setFont("Helvetica-Bold", 8.5)
        self.setFillColor(NAVY_DARK)
        self.drawString(MARGIN_LEFT, header_y, "VANGUARD  |  DIAGNOSTIC ENGINEERING DOSSIER")

        self.setFont("Helvetica", 8.5)
        self.setFillColor(TEXT_MUTED)
        self.drawRightString(
            PAGE_WIDTH - MARGIN_RIGHT,
            header_y,
            f"ENGINE UNIT #{self._engine_id}  |  EVALUATION CYCLE {self._selected_cycle}",
        )

        # Bottom footer rule & text
        footer_y = 11 * mm
        self.setStrokeColor(BORDER_GRAY)
        self.setLineWidth(0.75)
        self.line(MARGIN_LEFT, footer_y + 4 * mm, PAGE_WIDTH - MARGIN_RIGHT, footer_y + 4 * mm)

        self.setFont("Helvetica", 7.5)
        self.setFillColor(TEXT_MUTED)
        self.drawString(
            MARGIN_LEFT,
            footer_y,
            "Research Prototype (NASA C-MAPSS FD001) - Not for Operational Airworthiness Decisions",
        )
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(NAVY_DARK)
        self.drawRightString(
            PAGE_WIDTH - MARGIN_RIGHT,
            footer_y,
            f"Page {page_num} of {total_pages}",
        )
        self.restoreState()


def _build_styles() -> dict[str, ParagraphStyle]:
    """Create cohesive aerospace typography styles for A4 diagnostic pages."""
    base = getSampleStyleSheet()
    return {
        "banner_title": ParagraphStyle(
            "VanguardBannerTitle",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=16,
            leading=20,
            textColor=WHITE,
            alignment=TA_LEFT,
        ),
        "banner_sub": ParagraphStyle(
            "VanguardBannerSub",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor("#E2E8F0"),
            alignment=TA_LEFT,
        ),
        "section_title": ParagraphStyle(
            "VanguardSectionTitle",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=16,
            textColor=NAVY_DARK,
            spaceBefore=2,
            spaceAfter=6,
        ),
        "subsection_title": ParagraphStyle(
            "VanguardSubsectionTitle",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=13,
            textColor=SLATE_ACCENT,
            spaceBefore=6,
            spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "VanguardBody",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.8,
            leading=12.5,
            textColor=TEXT_DARK,
            spaceAfter=4,
        ),
        "muted": ParagraphStyle(
            "VanguardMuted",
            parent=base["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=8.2,
            leading=11.5,
            textColor=TEXT_MUTED,
            spaceAfter=4,
        ),
        "caption": ParagraphStyle(
            "VanguardCaption",
            parent=base["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=7.8,
            leading=10.5,
            textColor=TEXT_MUTED,
            alignment=TA_CENTER,
            spaceBefore=2,
            spaceAfter=6,
        ),
        "th": ParagraphStyle(
            "VanguardTH",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.0,
            leading=10.5,
            textColor=WHITE,
        ),
        "td": ParagraphStyle(
            "VanguardTD",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=7.9,
            leading=10.5,
            textColor=TEXT_DARK,
        ),
        "td_bold": ParagraphStyle(
            "VanguardTDBold",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=7.9,
            leading=10.5,
            textColor=NAVY_DARK,
        ),
        "disclaimer_title": ParagraphStyle(
            "VanguardDisclaimerTitle",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.8,
            leading=12,
            textColor=AMBER_BORDER,
            spaceAfter=2,
        ),
        "disclaimer_body": ParagraphStyle(
            "VanguardDisclaimerBody",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.3,
            leading=11.8,
            textColor=TEXT_DARK,
        ),
    }


def _make_table(
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    col_widths: Sequence[float],
    styles: dict[str, ParagraphStyle],
    first_col_bold: bool = True,
) -> Table:
    """Create a safely wrapped, paginated ReportLab Table with repeating header."""
    table_data: list[list[Paragraph]] = [
        [Paragraph(_xml_escape(h), styles["th"]) for h in headers]
    ]
    for row in rows:
        formatted_row = []
        for idx, cell in enumerate(row):
            cell_style = styles["td_bold"] if (idx == 0 and first_col_bold) else styles["td"]
            formatted_row.append(Paragraph(_xml_escape(cell), cell_style))
        table_data.append(formatted_row)

    tbl = Table(table_data, colWidths=list(col_widths), repeatRows=1)
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY_DARK),
                ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, ALT_ROW_BG]),
                ("GRID", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
                ("LINEBELOW", (0, 0), (-1, 0), 1.2, SLATE_ACCENT),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return tbl


def _make_callout_box(
    title: str,
    body_text: str,
    styles: dict[str, ParagraphStyle],
    bg_color: colors.Color = AMBER_BG,
    border_color: colors.Color = AMBER_BORDER,
) -> Table:
    """Render a full-width bordered callout box safe for grayscale printing."""
    content = [
        [Paragraph(_xml_escape(title), styles["disclaimer_title"])],
        [Paragraph(_xml_escape(body_text), styles["disclaimer_body"])],
    ]
    box = Table(content, colWidths=[CONTENT_WIDTH])
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg_color),
                ("BOX", (0, 0), (-1, -1), 1.0, border_color),
                ("LINEBEFORE", (0, 0), (0, -1), 3.5, border_color),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (0, 0), 7),
                ("BOTTOMPADDING", (0, -1), (-1, -1), 7),
                ("TOPPADDING", (0, 1), (0, 1), 1),
            ]
        )
    )
    return box


def _figure_to_image(
    fig: matplotlib.figure.Figure,
    width_mm: float = 170.0,
    max_height_mm: float = 95.0,
    dpi: int = 180,
) -> Image:
    """Convert a Matplotlib Figure to a bounded ReportLab Image flowable and close it."""
    buf = io.BytesIO()
    try:
        fig.savefig(buf, format="png", dpi=dpi, bbox_inches="tight", facecolor=fig.get_facecolor())
        buf.seek(0)
        fig_w_in, fig_h_in = fig.get_size_inches()
        aspect = fig_h_in / max(fig_w_in, 1e-6)
        target_w = width_mm * mm
        target_h = target_w * aspect
        max_h = max_height_mm * mm
        if target_h > max_h:
            scale = max_h / target_h
            target_h = max_h
            target_w = target_w * scale
        return Image(buf, width=target_w, height=target_h)
    finally:
        plt.close(fig)


def _resolve_active_sensors(
    causal_df: pd.DataFrame,
    selected_sensors: Sequence[str] | None,
    limit: int = 4,
) -> list[str]:
    """Select up to `limit` valid sensors present in causal_df."""
    if causal_df.empty:
        return []
    informative = get_informative_sensors(causal_df)
    candidates = [s for s in (selected_sensors or []) if s in causal_df.columns]
    if not candidates:
        candidates = [s for s in DEFAULT_ANALYTICS_SENSORS if s in causal_df.columns]
    if not candidates:
        candidates = [s for s in informative if s in causal_df.columns]
    return candidates[:limit]


def _build_page_1_executive_summary(
    engine_id: int,
    selected_cycle: int,
    pred_res: PredictionResult,
    max_observed_cycle: int | None,
    dataset_label: str,
    timestamp_str: str,
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    """Build Page 1: Executive Diagnostic Summary."""
    story: list[Any] = []

    # Navy Branding Banner
    banner_rows = [
        [Paragraph("VANGUARD", styles["banner_title"])],
        [
            Paragraph(
                "Intelligent Predictive Maintenance &amp; Turbofan Diagnostic Dossier",
                styles["banner_sub"],
            )
        ],
        [
            Paragraph(
                _xml_escape(f"Generated: {timestamp_str}  |  Dataset: {dataset_label}"),
                styles["banner_sub"],
            )
        ],
    ]
    banner = Table(banner_rows, colWidths=[CONTENT_WIDTH])
    banner.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), NAVY_DARK),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (0, 0), 10),
                ("BOTTOMPADDING", (0, -1), (-1, -1), 10),
                ("TOPPADDING", (0, 1), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, 1), 2),
            ]
        )
    )
    story.append(banner)
    story.append(Spacer(1, 7 * mm))

    story.append(Paragraph("1. Executive Diagnostic Summary", styles["section_title"]))
    story.append(
        Paragraph(
            "This diagnostic dossier summarizes causal Remaining Useful Life (RUL) estimation, "
            "finite-sample conformal uncertainty intervals, observed engine telemetry, and "
            "statistical degradation indicators computed strictly through the selected operating cycle.",
            styles["body"],
        )
    )
    story.append(Spacer(1, 3 * mm))

    # Asset & Evaluation Context Table
    obs_span = (
        f"Cycle {selected_cycle} of {max_observed_cycle} available cycles"
        if max_observed_cycle is not None
        else f"Cycle {selected_cycle}"
    )
    meta_rows = [
        ["Engine Unit Identifier", f"Engine #{engine_id}"],
        ["Selected Operating Cycle (Horizon t)", obs_span],
        ["Report Generation Timestamp", timestamp_str],
        ["Telemetry Dataset Source", dataset_label],
        ["Inference Model Artifact", pred_res.model_name],
        ["Uncertainty Calibrator", pred_res.calibrator_name],
        ["Input Feature Schema", f"{pred_res.feature_count} causal F2 temporal predictors (strictly <= t)"],
    ]
    story.append(
        _make_table(
            headers=["Diagnostic Dossier Attribute", "Recorded Value"],
            rows=meta_rows,
            col_widths=[62 * mm, CONTENT_WIDTH - 62 * mm],
            styles=styles,
        )
    )
    story.append(Spacer(1, 6 * mm))

    # Prognostic Prediction & Uncertainty Summary Table
    story.append(Paragraph("Prognostic Assessment &amp; Conformal Uncertainty Bounds", styles["subsection_title"]))
    width_90 = pred_res.upper_90 - pred_res.lower_90
    width_95 = pred_res.upper_95 - pred_res.lower_95
    active_pct = int(round(pred_res.selected_confidence * 100))

    kpi_rows = [
        [
            "Predicted Remaining Useful Life (RUL)",
            f"{pred_res.predicted_rul:.1f} operating cycles",
            "Non-negative point estimate from frozen Phase 7 XGBoost model",
        ],
        [
            "Illustrative Health Category",
            pred_res.health_category,
            pred_res.category_description,
        ],
        [
            "90% Conformal Prediction Interval",
            f"[{pred_res.lower_90:.1f}, {pred_res.upper_90:.1f}] cycles",
            f"Interval width: {width_90:.1f} cycles (Phase 8.2 locally-adaptive)",
        ],
        [
            "95% Conformal Prediction Interval",
            f"[{pred_res.lower_95:.1f}, {pred_res.upper_95:.1f}] cycles",
            f"Interval width: {width_95:.1f} cycles (Phase 8.2 locally-adaptive)",
        ],
        [
            "Active Dashboard Confidence Level",
            f"{active_pct}% marginal target",
            f"Active bounds: [{pred_res.selected_lower:.1f}, {pred_res.selected_upper:.1f}] cycles",
        ],
    ]
    story.append(
        _make_table(
            headers=["Prognostic Metric", "Estimate / Interval", "Interpretation & Scope"],
            rows=kpi_rows,
            col_widths=[54 * mm, 44 * mm, CONTENT_WIDTH - 98 * mm],
            styles=styles,
        )
    )
    story.append(Spacer(1, 7 * mm))

    # Prominent Prototype Disclaimer
    story.append(
        _make_callout_box(
            title="MANDATORY RESEARCH-PROTOTYPE & AIRWORTHINESS DISCLAIMER",
            body_text=(
                f"{REPORT_PROTOTYPE_DISCLAIMER} "
                "Conformal prediction intervals are calibrated on simulated NASA C-MAPSS FD001 Phase 2 "
                "validation residuals under exchangeability assumptions and do not constitute certified "
                "real-world safety bounds."
            ),
            styles=styles,
            bg_color=AMBER_BG,
            border_color=AMBER_BORDER,
        )
    )
    return story


def _build_page_2_engine_telemetry(
    engine_id: int,
    selected_cycle: int,
    causal_df: pd.DataFrame,
    selected_sensors: Sequence[str] | None,
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    """Build Page 2: Engine Telemetry (Strictly Causal <= t)."""
    story: list[Any] = [
        Paragraph("2. Engine Telemetry &amp; Observed Sensor Signatures", styles["section_title"]),
        Paragraph(
            f"All telemetry values, baseline means, and historical trend curves below are strictly filtered "
            f"to Engine #{engine_id} observations with time_in_cycles <= {selected_cycle}. Future observations "
            f"beyond cycle {selected_cycle} are excluded.",
            styles["body"],
        ),
        Spacer(1, 2 * mm),
    ]

    if causal_df.empty:
        story.append(
            _make_callout_box(
                title="TELEMETRY DATA UNAVAILABLE",
                body_text=(
                    f"No causal telemetry observations were provided for Engine #{engine_id} "
                    f"at or before cycle {selected_cycle}. Summary telemetry tables and trend charts "
                    "are omitted."
                ),
                styles=styles,
                bg_color=ICE_TINT,
                border_color=SLATE_ACCENT,
            )
        )
        return story

    active_sensors = _resolve_active_sensors(causal_df, selected_sensors, limit=4)
    all_informative = get_informative_sensors(causal_df)
    table_sensors = list(dict.fromkeys([*active_sensors, *all_informative[:6]]))[:6]

    # Sensor Telemetry Summary Table
    story.append(Paragraph("Selected Sensor Readings &amp; Statistical Indicators", styles["subsection_title"]))
    sensor_rows: list[list[str]] = []
    for s_col in table_sensors:
        try:
            summary = compute_sensor_summary(causal_df, s_col, baseline_window=10)
        except Exception:
            continue
        meta = SENSOR_METADATA.get(s_col, {"name": s_col, "unit": "-"})
        unit_label = meta["unit"] if meta["unit"] != "-" else "dimless"
        sensor_rows.append(
            [
                s_col.upper(),
                f"{meta['name']} [{unit_label}]",
                f"{summary['current_value']:.2f}",
                f"{summary['initial_baseline']:.2f}",
                f"{summary['delta_abs']:+.2f} ({summary['delta_pct']:+.1f}%)",
                f"{summary['slope_per_cycle']:+.2e}",
            ]
        )

    if sensor_rows:
        story.append(
            _make_table(
                headers=[
                    "Channel",
                    "NASA C-MAPSS Channel & Unit",
                    f"Val (t={selected_cycle})",
                    "Base (1-10c)",
                    "Net Drift (Delta)",
                    "Slope / Cycle",
                ],
                rows=sensor_rows,
                col_widths=[22 * mm, 58 * mm, 21 * mm, 22 * mm, 29 * mm, CONTENT_WIDTH - 152 * mm],
                styles=styles,
            )
        )
    else:
        story.append(Paragraph("No valid sensor channels available to tabulate.", styles["muted"]))

    story.append(Spacer(1, 3 * mm))

    # Historical Sensor Trends Chart with Current-Cycle Marker
    if active_sensors:
        story.append(Paragraph("Historical Sensor Trends (with Current-Cycle Horizon Marker)", styles["subsection_title"]))
        trends_fig = create_sensor_trends_figure(causal_df, active_sensors[:3], selected_cycle)
        story.append(_figure_to_image(trends_fig, width_mm=168.0, max_height_mm=98.0))
        story.append(
            Paragraph(
                f"Figure 2.1: Causal historical telemetry for {', '.join(s.upper() for s in active_sensors[:3])} "
                f"from Cycle 1 to {selected_cycle}. Dashed vertical marker indicates selected evaluation cycle t={selected_cycle}.",
                styles["caption"],
            )
        )
    return story


def _build_page_3_rul_trajectory(
    engine_id: int,
    selected_cycle: int,
    pred_res: PredictionResult,
    hist_preds: pd.DataFrame | None,
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    """Build Page 3: RUL Trajectory & Conformal Uncertainty."""
    story: list[Any] = [
        Paragraph("3. RUL Prediction Trajectory &amp; Conformal Uncertainty", styles["section_title"]),
        Paragraph(
            "The trajectory view below separates causally observed history (solid curve, cycles <= t) from "
            "retrospective model predictions generated at later cycles (dashed gray line, cycles > t, when available). "
            "Future cycles never influence point predictions or conformal intervals at cycle t.",
            styles["body"],
        ),
        Spacer(1, 2 * mm),
    ]

    if hist_preds is not None and not hist_preds.empty and CYCLE_COLUMN in hist_preds.columns:
        sorted_hist = hist_preds.sort_values(CYCLE_COLUMN).copy()
        traj_fig = create_replay_trajectory_figure(sorted_hist, selected_cycle)
        story.append(_figure_to_image(traj_fig, width_mm=170.0, max_height_mm=92.0))
        has_future = bool((sorted_hist[CYCLE_COLUMN] > selected_cycle).any())
        future_note = (
            "Dashed line after t shows retrospective model predictions (not true RUL labels)."
            if has_future
            else "Trajectory ends at the selected evaluation horizon t."
        )
        story.append(
            Paragraph(
                f"Figure 3.1: Engine #{engine_id} sequential RUL estimates with 95% conformal envelope. {future_note}",
                styles["caption"],
            )
        )
    else:
        story.append(
            _make_callout_box(
                title="FULL TRAJECTORY HISTORY UNAVAILABLE",
                body_text=(
                    "Full cycle-by-cycle RUL history was not supplied to this report call. "
                    f"Single-cycle point RUL ({pred_res.predicted_rul:.1f} cycles) and conformal intervals "
                    f"at cycle {selected_cycle} remain verified and are illustrated below."
                ),
                styles=styles,
                bg_color=ICE_TINT,
                border_color=SLATE_ACCENT,
            )
        )
        story.append(Spacer(1, 3 * mm))

    # Conformal Interval Comparison Gauge (90% vs 95%)
    gauge_fig = create_conformal_gauge_figure(
        pred_res.predicted_rul,
        pred_res.lower_90,
        pred_res.upper_90,
        pred_res.lower_95,
        pred_res.upper_95,
    )
    story.append(_figure_to_image(gauge_fig, width_mm=166.0, max_height_mm=56.0))
    story.append(
        Paragraph(
            f"Figure 3.2: Comparison of locally-adaptive 90% and 95% conformal prediction intervals at Cycle {selected_cycle}.",
            styles["caption"],
        )
    )

    # Milestone / Horizon Table
    milestone_rows = [
        [
            f"Current Evaluation Horizon (t = {selected_cycle})",
            f"{pred_res.predicted_rul:.1f} c",
            f"[{pred_res.lower_90:.1f}, {pred_res.upper_90:.1f}] c",
            f"[{pred_res.lower_95:.1f}, {pred_res.upper_95:.1f}] c",
            pred_res.health_category,
        ]
    ]
    if hist_preds is not None and not hist_preds.empty:
        causal_hist = hist_preds.loc[hist_preds[CYCLE_COLUMN] <= selected_cycle].sort_values(CYCLE_COLUMN)
        if not causal_hist.empty:
            first_row = causal_hist.iloc[0]
            c0 = int(first_row[CYCLE_COLUMN])
            if c0 != selected_cycle:
                milestone_rows.insert(
                    0,
                    [
                        f"Initial Observed Cycle (t = {c0})",
                        f"{float(first_row['predicted_rul']):.1f} c",
                        f"[{float(first_row['lower_90']):.1f}, {float(first_row['upper_90']):.1f}] c",
                        f"[{float(first_row['lower_95']):.1f}, {float(first_row['upper_95']):.1f}] c",
                        "Causal History",
                    ],
                )
            if len(causal_hist) >= 4:
                mid_row = causal_hist.iloc[len(causal_hist) // 2]
                cm = int(mid_row[CYCLE_COLUMN])
                if cm not in (c0, selected_cycle):
                    milestone_rows.insert(
                        1,
                        [
                            f"Mid-History Checkpoint (t = {cm})",
                            f"{float(mid_row['predicted_rul']):.1f} c",
                            f"[{float(mid_row['lower_90']):.1f}, {float(mid_row['upper_90']):.1f}] c",
                            f"[{float(mid_row['lower_95']):.1f}, {float(mid_row['upper_95']):.1f}] c",
                            "Causal History",
                        ],
                    )

    story.append(
        _make_table(
            headers=["Trajectory Checkpoint", "Point RUL", "90% Conformal CI", "95% Conformal CI", "Status"],
            rows=milestone_rows,
            col_widths=[55 * mm, 21 * mm, 35 * mm, 35 * mm, CONTENT_WIDTH - 146 * mm],
            styles=styles,
        )
    )
    story.append(Spacer(1, 3 * mm))
    story.append(
        Paragraph(
            "Uncertainty Caveat: Conformal prediction guarantees marginal empirical coverage (~90% / ~95%) "
            "on exchangeable simulated test units from the same FD001 operating regime; intervals are not "
            "guaranteed real-world operational safety bounds.",
            styles["muted"],
        )
    )
    return story


def _build_page_4_statistical_analytics(
    engine_id: int,
    selected_cycle: int,
    causal_df: pd.DataFrame,
    selected_sensors: Sequence[str] | None,
    styles: dict[str, ParagraphStyle],
) -> list[Any]:
    """Build Page 4: Statistical Analytics (Correlation, Rolling Stats, Drift)."""
    story: list[Any] = [
        Paragraph("4. Causal Statistical Analytics &amp; Drift Forensics", styles["section_title"]),
        Paragraph(
            f"Empirical rolling statistics, Pearson correlation structure, and linear drift estimates below "
            f"are calculated exclusively on Engine #{engine_id} cycles <= {selected_cycle}. High correlation "
            "reflects coupled gas-path thermodynamics and does not establish physical failure causation.",
            styles["body"],
        ),
        Spacer(1, 2 * mm),
    ]

    if causal_df.empty or len(causal_df) < 2:
        story.append(
            _make_callout_box(
                title="INSUFFICIENT HISTORY FOR STATISTICAL ANALYTICS",
                body_text=(
                    f"At least 2 operating cycles are required to compute rolling standard deviation, "
                    f"Pearson correlations, and drift slopes (currently {len(causal_df)} cycle(s) available)."
                ),
                styles=styles,
                bg_color=ICE_TINT,
                border_color=SLATE_ACCENT,
            )
        )
        return story

    active_sensors = _resolve_active_sensors(causal_df, selected_sensors, limit=4)
    focus_sensor = active_sensors[0] if active_sensors else "sensor_2"
    focus_meta = SENSOR_METADATA.get(focus_sensor, {"name": focus_sensor, "unit": "-"})

    # 4.1 Rolling Statistics Figure
    story.append(Paragraph("Trailing Rolling Mean &amp; +/- 2-sigma Volatility Envelope", styles["subsection_title"]))
    c_arr, raw_arr, r_mean, r_std = compute_rolling_statistics(causal_df, focus_sensor, window=15)
    roll_fig = create_rolling_sensor_figure(
        c_arr, raw_arr, r_mean, r_std, focus_meta["name"], focus_meta["unit"], selected_cycle
    )
    story.append(_figure_to_image(roll_fig, width_mm=164.0, max_height_mm=56.0))
    story.append(
        Paragraph(
            f"Figure 4.1: Trailing 15-cycle causal rolling mean and +/- 2-sigma volatility envelope for "
            f"{focus_sensor.upper()} ({focus_meta['name']}) up to Cycle {selected_cycle}.",
            styles["caption"],
        )
    )

    # 4.2 Correlation Heatmap & Top Pairs
    informative_cols = get_informative_sensors(causal_df)
    corr_df = compute_correlation_matrix(causal_df, informative_cols[:10] if informative_cols else None)
    if not corr_df.empty and len(corr_df.columns) >= 2:
        story.append(Paragraph("Cross-Sensor Pearson Correlation Matrix", styles["subsection_title"]))
        corr_fig = create_correlation_heatmap_figure(corr_df)
        story.append(_figure_to_image(corr_fig, width_mm=118.0, max_height_mm=65.0))
        story.append(
            Paragraph(
                f"Figure 4.2: Pairwise linear Pearson correlation (r) across {len(corr_df.columns)} active "
                f"variable channels observed through Cycle {selected_cycle}.",
                styles["caption"],
            )
        )

        # Extract top 3 strongest absolute correlation pairs
        corr_unstacked = corr_df.where(~np.eye(len(corr_df), dtype=bool)).unstack().dropna()
        top_pairs = corr_unstacked.abs().sort_values(ascending=False)
        pair_rows: list[list[str]] = []
        seen: set[tuple[str, str]] = set()
        for (s1, s2), _ in top_pairs.items():
            key = tuple(sorted((s1, s2)))
            if key in seen:
                continue
            seen.add(key)
            r_val = float(corr_df.loc[s1, s2])
            n1 = SENSOR_METADATA.get(s1, {}).get("name", s1)
            n2 = SENSOR_METADATA.get(s2, {}).get("name", s2)
            pair_rows.append(
                [
                    f"{s1.upper()} <-> {s2.upper()}",
                    f"{n1} vs {n2}",
                    f"{r_val:+.3f}",
                    "Positive Coupling" if r_val >= 0 else "Inverse Coupling",
                ]
            )
            if len(pair_rows) >= 3:
                break

        if pair_rows:
            story.append(
                _make_table(
                    headers=["Channel Pair", "Paired Telemetry Descriptions", "Pearson r", "Linear Association"],
                    rows=pair_rows,
                    col_widths=[40 * mm, 78 * mm, 20 * mm, CONTENT_WIDTH - 138 * mm],
                    styles=styles,
                )
            )
    else:
        story.append(
            Paragraph(
                "Cross-sensor correlation matrix unavailable (insufficient non-constant variance in observed window).",
                styles["muted"],
            )
        )

    story.append(Spacer(1, 2 * mm))
    story.append(
        Paragraph(
            "Indicator Definitions: Rolling Mean tracks local baseline shift without lookahead; +/- 2-sigma "
            "Envelope tracks local sample dispersion; OLS Linear Slope quantifies average per-cycle drift rate "
            "over cycles 1..t; Pearson r measures linear co-movement (-1 to +1) only.",
            styles["muted"],
        )
    )
    return story


def _build_page_5_model_governance(styles: dict[str, ParagraphStyle]) -> list[Any]:
    """Build Page 5: Model Provenance, 150-Feature Schema & Research Governance."""
    story: list[Any] = [
        Paragraph("5. Model Provenance, Schema &amp; Research Governance", styles["section_title"]),
        Paragraph(
            "This section documents frozen research artifacts, input feature construction, benchmark dataset scope, "
            "and institutional governance statuses governing the VANGUARD predictive maintenance prototype.",
            styles["body"],
        ),
        Spacer(1, 2 * mm),
    ]

    gov_rows = [
        [
            "Phase 7 Champion Model",
            "XGBoost Regressor Pipeline (models/phase7/final_xgboost_pipeline.joblib). Frozen after Phase 7 evaluation; "
            "retraining and hyperparameter tuning are disabled in the dashboard.",
        ],
        [
            "Phase 8.2 Conformal Calibrator",
            "Locally-Adaptive Split Conformal Calibrator (models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib). "
            "Calibrated strictly on 20 held-out Phase 2 validation engines (4,070 operating cycles); zero test labels accessed.",
        ],
        [
            "150-Feature Input Schema (F2)",
            "Exact ordered vector: 3 operational settings (op_setting_1..3) + 147 temporal sensor features across all "
            "21 sensors (raw value + trailing rolling mean and OLS rolling slope over windows w in {5, 10, 20} cycles, "
            "with center=False and per-engine causal boundary resets; median imputation fitted on training only).",
        ],
        [
            "Benchmark Dataset Provenance",
            "NASA C-MAPSS FD001 simulated turbofan degradation dataset (100 training engines, 100 test trajectories). "
            "Dashboard inference never accesses RUL_FD001.txt ground-truth labels or sealed Phase 8.5 predictions.",
        ],
        [
            "Phase 8.5 Qualification Status",
            "CLOSED_WITH_QUALIFICATIONS: Execution and numerical integrity certified (Track A); preregistered monotonicity "
            "hypothesis CRIT-8.5.1 / RQ5-H5 failed (Track B), while critical late-life precision CRIT-8.5.2 passed "
            "(MedAE 2.01 cycles for RUL <= 10 cycles).",
        ],
        [
            "Phase 8.6 & Phase 9 Status",
            "Phase 8.6 protocol design under review; execution remains UNAUTHORIZED (embargo strictly active). "
            "Phase 9 has not started.",
        ],
    ]
    story.append(
        _make_table(
            headers=["Governance Dimension", "Authoritative Provenance & Operational Boundary"],
            rows=gov_rows,
            col_widths=[48 * mm, CONTENT_WIDTH - 48 * mm],
            styles=styles,
        )
    )
    story.append(Spacer(1, 5 * mm))

    story.append(Paragraph("Model Limitations &amp; Epistemic Boundaries", styles["subsection_title"]))
    limitations = [
        "1. Simulation Domain Scope: Evaluated exclusively under FD001 single operating condition (sea-level static) and HPC degradation mode; performance under multi-regime flight profiles is unverified.",
        "2. Non-Monotonic Early-Life Error: Phase 8.5 demonstrated higher prognostic error and trajectory volatility in early-to-mid life (> 50 cycles RUL) than in terminal wear.",
        "3. Illustrative Health Categories: Critical / Warning / Caution / Nominal thresholds are demonstration conventions, not OEM or FAA/EASA maintenance dispatch criteria.",
        "4. Telemetry vs. Physical Inspection: C-MAPSS station descriptors do not justify component teardown diagnoses without independent physical inspection.",
    ]
    for item in limitations:
        story.append(Paragraph(_xml_escape(item), styles["body"]))

    story.append(Spacer(1, 5 * mm))
    story.append(
        _make_callout_box(
            title="OPERATIONAL AIRWORTHINESS & GOVERNANCE NOTICE",
            body_text=REPORT_PROTOTYPE_DISCLAIMER,
            styles=styles,
            bg_color=AMBER_BG,
            border_color=AMBER_BORDER,
        )
    )
    return story


def generate_diagnostic_pdf_bytes(
    engine_id: int,
    selected_cycle: int,
    pred_res: PredictionResult,
    full_trajectory: pd.DataFrame | None = None,
    hist_preds: pd.DataFrame | None = None,
    selected_sensors: Sequence[str] | None = None,
    dataset_label: str = "NASA C-MAPSS FD001 (Built-in)",
    generated_at: datetime | None = None,
) -> bytes:
    """Compile a multi-page A4 diagnostic PDF dossier and return raw PDF bytes.

    Parameters:
        engine_id: Selected physical turbofan identifier (> 0).
        selected_cycle: Selected causal evaluation cycle (> 0).
        pred_res: Frozen champion PredictionResult matching (engine_id, selected_cycle).
        full_trajectory: Optional engine trajectory DataFrame; sliced strictly to <= selected_cycle.
        hist_preds: Optional RUL trajectory prediction history DataFrame.
        selected_sensors: Optional list of user-selected sensor column names.
        dataset_label: Human-readable telemetry source identifier.
        generated_at: Optional explicit UTC timestamp for deterministic testing.

    Returns:
        In-memory PDF file payload starting with ``%PDF-``.
    """
    if not isinstance(engine_id, (int, np.integer)) or int(engine_id) <= 0:
        raise ValueError(f"Invalid engine_id: {engine_id}. Must be a positive integer.")
    if not isinstance(selected_cycle, (int, np.integer)) or int(selected_cycle) <= 0:
        raise ValueError(f"Invalid selected_cycle: {selected_cycle}. Must be a positive integer.")
    if pred_res is None or not isinstance(pred_res, PredictionResult):
        raise ValueError("A valid PredictionResult instance is required to generate the diagnostic PDF.")

    eid = int(engine_id)
    cycle_t = int(selected_cycle)

    if pred_res.engine_id != eid or pred_res.selected_cycle != cycle_t:
        raise ValueError(
            f"PredictionResult ({pred_res.engine_id}, cycle {pred_res.selected_cycle}) "
            f"does not match requested (Engine #{eid}, cycle {cycle_t})."
        )

    # Filter telemetry defensively by engine ID and strictly <= selected_cycle
    if full_trajectory is not None and not full_trajectory.empty:
        traj_filtered = full_trajectory
        if ID_COLUMN in traj_filtered.columns:
            traj_filtered = traj_filtered.loc[traj_filtered[ID_COLUMN] == eid]
        max_observed_cycle = int(traj_filtered[CYCLE_COLUMN].max()) if not traj_filtered.empty else None
        causal_df = slice_causal_trajectory(traj_filtered, cycle_t) if not traj_filtered.empty else pd.DataFrame()
    else:
        max_observed_cycle = None
        causal_df = pd.DataFrame()

    ts = generated_at or datetime.now(timezone.utc)
    timestamp_str = ts.strftime("%Y-%m-%d %H:%M:%S UTC")

    styles = _build_styles()
    story: list[Any] = []
    story.extend(
        _build_page_1_executive_summary(
            eid, cycle_t, pred_res, max_observed_cycle, dataset_label, timestamp_str, styles
        )
    )
    story.append(PageBreak())
    story.extend(_build_page_2_engine_telemetry(eid, cycle_t, causal_df, selected_sensors, styles))
    story.append(PageBreak())
    story.extend(_build_page_3_rul_trajectory(eid, cycle_t, pred_res, hist_preds, styles))
    story.append(PageBreak())
    story.extend(_build_page_4_statistical_analytics(eid, cycle_t, causal_df, selected_sensors, styles))
    story.append(PageBreak())
    story.extend(_build_page_5_model_governance(styles))

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=MARGIN_LEFT,
        rightMargin=MARGIN_RIGHT,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
        title=f"VANGUARD Diagnostic Dossier - Engine #{eid} (Cycle {cycle_t})",
        author="VANGUARD Aerospace Predictive Maintenance Prototype",
        subject="NASA C-MAPSS FD001 Causal RUL Diagnostic Report & Research Governance",
        creator="ReportLab PDF Engine (VANGUARD Stage 5)",
    )

    def _canvas_factory(*args: Any, **kwargs: Any) -> _NumberedCanvas:
        return _NumberedCanvas(*args, engine_id=eid, selected_cycle=cycle_t, **kwargs)

    doc.build(story, canvasmaker=_canvas_factory)
    pdf_bytes = buffer.getvalue()
    if not pdf_bytes.startswith(b"%PDF-"):
        raise RuntimeError("Generated PDF payload is invalid (missing %PDF- header).")
    return pdf_bytes
