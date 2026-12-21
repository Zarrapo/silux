"""Prototype (not to merge): a maker's mark beside a part's name.

The author's idea: a logo per maker in CPU and Graphics. Intel, AMD and
NVIDIA each require a licence or written permission for their logos
(Intel's trademark page, AMD's brand-assets terms, NVIDIA's logo and brand
guidelines), and Simple Icons, CC0 as a project, says CC0 doesn't cover the
marks it draws. So no logo file is shipped: the maker's name is written as
a wordmark, in the theme's type, and a maker not recognised gets the
section's own icon.
"""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QFontMetrics
from PySide6.QtWidgets import QHBoxLayout, QLabel, QWidget

from . import icons, theme
from .theme import Palette, ui_font

# The makers with a mark of their own: the name each is written as. A
# maker's name as the drivers give it maps here; any other gets the icon.
MAKERS = {"intel": "Intel", "genuineintel": "Intel", "amd": "AMD", "authenticamd": "AMD",
          "advanced micro devices": "AMD", "ati": "AMD", "nvidia": "NVIDIA"}


def maker(vendor: Optional[str]) -> Optional[str]:
    """«AMD» for «AMD», «AuthenticAMD» or «Advanced Micro Devices, Inc.»;
    None for a maker without a mark here."""
    if not vendor:
        return None
    name = vendor.strip().lower().rstrip(".").removesuffix(", inc").removesuffix(" inc")
    return MAKERS.get(name) or next((mark for key, mark in MAKERS.items()
                                     if name.startswith(key + " ")), None)


class BrandMark(QLabel):
    """The maker's name as a wordmark, or the section's icon."""

    def __init__(self, section: str, palette: Palette, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._section, self._palette = section, palette
        self.setObjectName("BrandMark")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # A box of its own, so the mark doesn't read as the start of the name.
        self.setStyleSheet(f"QLabel#BrandMark {{ border: 1px solid {palette.line}; "
                           f"border-radius: 6px; background: {palette.surface_alt}; "
                           f"color: {palette.ink}; }}")
        side = int(theme.METRICS.base_pt * 3.2)
        self.setFixedSize(int(side * 1.4), side)
        self._vendor: Optional[str] = "\0"

    def set_vendor(self, vendor: Optional[str]) -> None:
        if vendor == self._vendor:
            return
        self._vendor = vendor
        mark = maker(vendor)
        if mark is not None:
            self.clear()
            font = ui_font(int(theme.METRICS.base_pt * 1.2), QFont.Weight.Black)
            self.setFont(font)
            self.setText(mark)
            # As wide as the name and some air, never narrower than the icon's.
            width = QFontMetrics(font).horizontalAdvance(mark) + self.height() // 2
            self.setFixedWidth(max(width, int(self.height() * 1.4)))
            self.setToolTip(vendor or "")
            return
        self.setFixedWidth(int(self.height() * 1.4))
        pixmap = icons.nav_pixmap(self._section, self._palette.muted, self.height() - 8)
        self.clear()
        if pixmap is not None:
            self.setPixmap(pixmap)
        self.setToolTip(vendor or "")


def beside(mark: BrandMark, title: QWidget) -> QWidget:
    """The mark to the left of a header's title, the title taking the rest."""
    row_widget = QWidget()
    row = QHBoxLayout(row_widget)
    row.setContentsMargins(0, 0, 0, 0)
    row.setSpacing(theme.METRICS.card_gap)
    row.addWidget(mark, 0, Qt.AlignmentFlag.AlignVCenter)
    row.addWidget(title, 1)
    return row_widget
