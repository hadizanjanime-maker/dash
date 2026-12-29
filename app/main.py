"""Application entry point."""

import sys
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("سامانه تحلیل و ارزیابی عملکرد یگان‌ها")
        self.resize(1100, 720)
        label = QLabel("نسخه آغازین سامانه؛ موتور دریافت و تحلیل فایل‌ها در حال توسعه است.")
        label.setWordWrap(True)
        label.setStyleSheet("font-size: 18px; padding: 32px;")
        self.setCentralWidget(label)


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
