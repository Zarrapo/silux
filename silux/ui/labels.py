"""The label every text of the window is in."""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QWidget

from .. import render


class Label(QLabel):
    """A `QLabel` that never leaves a figure on one line and its unit on the
    next (`render.keep_units`).

    What it paints isn't quite what it was given, so `text()` gives back the
    latter: the report, copying and whoever compares it see a plain space.
    Whoever works out its lines on their own needs `painted_text()`.
    """

    def __init__(self, text: str = "", parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._given = ""
        if text:
            self.setText(text)

    def setText(self, text: str) -> None:  # noqa: N802
        self._given = text
        super().setText(render.keep_units(text))

    def text(self) -> str:
        # A picture or `clear()` takes the text away without passing here.
        return self._given if super().text() else ""

    def painted_text(self) -> str:
        return super().text()

    def focusNextPrevChild(self, forward: bool) -> bool:  # noqa: N802
        """Shift+Tab leaves the label from a link that is its first text: Qt
        looks for the one before from there, finds the same and never leaves."""
        if not forward and self.hasSelectedText() and self.selectionStart() == 0:
            return QFrame.focusNextPrevChild(self, False)
        return super().focusNextPrevChild(forward)

    def focusInEvent(self, event) -> None:  # noqa: N802
        """With links the keyboard reaches, Tab goes straight to the first
        one: Qt first stops at the label with none marked, and Enter there
        does nothing."""
        super().focusInEvent(event)
        forward = event.reason() == Qt.FocusReason.TabFocusReason
        if (self.textInteractionFlags() & Qt.TextInteractionFlag.LinksAccessibleByKeyboard
                and (forward or event.reason() == Qt.FocusReason.BacktabFocusReason)
                and "<a " in self._given):
            self.focusNextPrevChild(forward)
