"""Tests for create_legend."""

import re

import pytest

from leafmap import common


def legend(**kwargs):
    return common.create_legend(draggable=False, **kwargs)


def offsets(html):
    """Return the CSS offsets of the legend box."""
    return dict(re.findall(r"^\s+(top|bottom|left|right): (\S+);", html, re.MULTILINE))


def test_legend_position_does_not_depend_on_earlier_legends():
    assert offsets(legend(position="bottomright")) == {"bottom": "20px", "right": "5px"}
    assert offsets(legend(position="bottomleft")) == {"bottom": "5px", "left": "5px"}
    assert offsets(legend(position="bottomright")) == {"bottom": "20px", "right": "5px"}


def test_legend_leaves_the_style_alone():
    style = {"border": "1px solid red", "bottom": "50px"}
    html = legend(position="bottomright", style=style)

    assert offsets(html) == {"bottom": "50px", "right": "5px"}
    assert "border: 1px solid red;" in html
    assert style == {"border": "1px solid red", "bottom": "50px"}


@pytest.mark.parametrize("draggable", [True, False])
def test_legend_colors(draggable):
    html = common.create_legend(
        legend_dict={"Water": "blue", "Trees": "#0f0", "Bare": "ff0000"},
        draggable=draggable,
    )

    colors = re.findall(r"background:([^;']+);", html)
    assert colors == ["#0000ff", "#00ff00", "#ff0000"]
