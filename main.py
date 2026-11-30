"""Entry point for the voting application."""

import sys

from PyQt6.QtWidgets import QApplication

from logic import Logic


def main() -> None:
    """Create the Qt application, show the voting window, and run it."""
    application = QApplication(sys.argv)
    window = Logic()
    window.show()
    sys.exit(application.exec())


if __name__ == "__main__":
    main()
