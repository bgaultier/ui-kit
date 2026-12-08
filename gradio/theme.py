"""Thème Gradio « La Suite numérique » construit à partir des tokens Cunningham du dépôt.

Les valeurs (couleurs, espacements, tailles de police) sont lues directement depuis
``packages/ui-tokens/src/lib/cunningham-tokens.ts`` pour rester synchronisées avec
le design system. Les variantes claires (``default``) et sombres (``dark``) des
tokens contextuels alimentent respectivement les variables standard et ``_dark``
de Gradio.
"""

import json
import re
from pathlib import Path

import gradio as gr

TOKENS_PATH = (
    Path(__file__).resolve().parent.parent
    / "packages"
    / "ui-tokens"
    / "src"
    / "lib"
    / "cunningham-tokens.ts"
)

_STEPS = ("050", "100", "200", "300", "400", "500", "600", "700", "800", "900", "950")
_FIELDS = ("c50", "c100", "c200", "c300", "c400", "c500", "c600", "c700", "c800", "c900", "c950")


def load_tokens() -> dict:
    source = TOKENS_PATH.read_text(encoding="utf-8")
    match = re.search(r"export const tokens = (\{.*\});", source, re.DOTALL)
    if not match:
        raise ValueError(f"Impossible d'extraire les tokens depuis {TOKENS_PATH}")
    return json.loads(match.group(1))


def _hue(colors: dict, prefix: str, name: str) -> gr.themes.Color:
    return gr.themes.Color(
        **{field: colors[f"{prefix}-{step}"] for field, step in zip(_FIELDS, _STEPS)},
        name=name,
    )


def _sizes(light: dict) -> tuple:
    spacings = light["globals"]["spacings"]
    font_sizes = light["globals"]["font"]["sizes"]
    spacing_size = gr.themes.Size(
        xxs=spacings["3xs"],
        xs=spacings["xs"],
        sm=spacings["sm"],
        md=spacings["base"],
        lg=spacings["md"],
        xl=spacings["lg"],
        xxl=spacings["xl"],
    )
    radius_size = gr.themes.Size(
        xxs=spacings["4xs"],
        xs=spacings["3xs"],
        sm=spacings["2xs"],
        md=spacings["xs"],
        lg=spacings["sm"],
        xl=spacings["base"],
        xxl=spacings["md"],
    )
    text_size = gr.themes.Size(
        xxs=font_sizes["xs"],
        xs=font_sizes["sm"],
        sm=font_sizes["md"],
        md=font_sizes["lg"],
        lg=font_sizes["xl"],
        xl=font_sizes["h3"],
        xxl=font_sizes["h1"],
    )
    return spacing_size, radius_size, text_size


def build_theme() -> gr.themes.Base:
    tokens = load_tokens()
    light = tokens["themes"]["default"]
    dark = tokens["themes"]["dark"]

    colors = light["globals"]["colors"]
    spacing_size, radius_size, text_size = _sizes(light)

    theme = gr.themes.Base(
        primary_hue=_hue(colors, "brand", "brand"),
        secondary_hue=_hue(colors, "blue-1", "blue-1"),
        neutral_hue=_hue(colors, "gray", "gray"),
        spacing_size=spacing_size,
        radius_size=radius_size,
        text_size=text_size,
        font=[gr.themes.GoogleFont("Roboto Flex"), "sans-serif"],
    )

    l_bg = light["contextuals"]["background"]
    l_fg = light["contextuals"]["content"]
    l_border = light["contextuals"]["border"]
    d_bg = dark["contextuals"]["background"]
    d_fg = dark["contextuals"]["content"]
    d_border = dark["contextuals"]["border"]

    return theme.set(
        body_background_fill=l_bg["surface"]["primary"],
        body_background_fill_dark=d_bg["surface"]["primary"],
        body_text_color=l_fg["semantic"]["neutral"]["primary"],
        body_text_color_dark=d_fg["semantic"]["neutral"]["primary"],
        background_fill_primary=l_bg["surface"]["primary"],
        background_fill_primary_dark=d_bg["surface"]["primary"],
        background_fill_secondary=l_bg["surface"]["secondary"],
        background_fill_secondary_dark=d_bg["surface"]["secondary"],
        code_background_fill=l_bg["semantic"]["contextual"]["primary"],
        code_background_fill_dark=d_bg["semantic"]["contextual"]["primary"],
        stat_background_fill=l_bg["surface"]["tertiary"],
        stat_background_fill_dark=d_bg["surface"]["tertiary"],
        block_background_fill=l_bg["surface"]["primary"],
        block_background_fill_dark=d_bg["surface"]["primary"],
        block_label_text_color=l_fg["semantic"]["neutral"]["secondary"],
        block_label_text_color_dark=d_fg["semantic"]["neutral"]["secondary"],
        block_title_text_color=l_fg["semantic"]["neutral"]["primary"],
        block_title_text_color_dark=d_fg["semantic"]["neutral"]["primary"],
        border_color_primary=l_border["surface"]["primary"],
        border_color_primary_dark=d_border["surface"]["primary"],
        button_primary_background_fill=l_bg["semantic"]["brand"]["primary"],
        button_primary_background_fill_hover=l_bg["semantic"]["brand"]["primary-hover"],
        button_primary_background_fill_dark=d_bg["semantic"]["brand"]["primary"],
        button_primary_background_fill_hover_dark=d_bg["semantic"]["brand"]["primary-hover"],
        button_primary_text_color=l_fg["semantic"]["brand"]["on-brand"],
        button_primary_text_color_dark=d_fg["semantic"]["brand"]["on-brand"],
        button_primary_border_color=l_bg["semantic"]["brand"]["primary"],
        button_primary_border_color_dark=d_border["semantic"]["brand"]["primary"],
        button_secondary_background_fill=l_bg["semantic"]["neutral"]["secondary"],
        button_secondary_background_fill_hover=l_bg["semantic"]["neutral"]["secondary-hover"],
        button_secondary_background_fill_dark=d_bg["semantic"]["neutral"]["secondary"],
        button_secondary_background_fill_hover_dark=d_bg["semantic"]["neutral"]["secondary-hover"],
        button_secondary_text_color=l_fg["semantic"]["neutral"]["primary"],
        button_secondary_text_color_dark=d_fg["semantic"]["neutral"]["primary"],
        button_secondary_border_color=l_border["semantic"]["neutral"]["secondary"],
        button_secondary_border_color_dark=d_border["semantic"]["neutral"]["secondary"],
        input_background_fill=l_bg["surface"]["primary"],
        input_background_fill_dark=d_bg["surface"]["secondary"],
        input_border_color=l_border["surface"]["primary"],
        input_border_color_dark=d_border["surface"]["primary"],
        input_border_color_focus=l_border["semantic"]["brand"]["primary"],
        input_border_color_focus_dark=d_border["semantic"]["brand"]["primary"],
        input_placeholder_color=l_fg["semantic"]["disabled"]["primary"],
        input_placeholder_color_dark=d_fg["semantic"]["disabled"]["primary"],
        slider_color=l_bg["semantic"]["brand"]["primary"],
        slider_color_dark=d_border["semantic"]["brand"]["primary"],
        checkbox_background_color=l_bg["surface"]["primary"],
        checkbox_background_color_dark=d_bg["surface"]["secondary"],
        checkbox_border_color=l_border["semantic"]["neutral"]["primary"],
        checkbox_border_color_dark=d_border["semantic"]["neutral"]["primary"],
        error_text_color=l_fg["semantic"]["error"]["primary"],
        error_text_color_dark=d_fg["semantic"]["error"]["primary"],
        error_background_fill=l_bg["semantic"]["error"]["tertiary"],
        error_background_fill_dark=d_bg["semantic"]["error"]["tertiary"],
        error_border_color=l_border["semantic"]["error"]["primary"],
        error_border_color_dark=d_border["semantic"]["error"]["primary"],
    )


theme = build_theme()

__all__ = ["build_theme", "load_tokens", "theme", "TOKENS_PATH"]
