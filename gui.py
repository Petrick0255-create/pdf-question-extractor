import sys
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QLabel,
    QFileDialog,
    QVBoxLayout,
    QMessageBox
)

from cutter import pdf_to_images


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("PDF 문제 추출기")
        self.resize(400, 250)

        self.label = QLabel("PDF를 선택하세요")

        self.btn_select = QPushButton("PDF 선택")
        self.btn_select.clicked.connect(self.select_pdf)

        layout = QVBoxLayout()

        layout.addWidget(self.label)
        layout.addWidget(self.btn_select)

        self.setLayout(layout)

    def select_pdf(self):

        pdf_path, _ = QFileDialog.getOpenFileName(
            self,
            "PDF 선택",
            "",
            "PDF Files (*.pdf)"
        )

        if not pdf_path:
            return

        self.label.setText("변환 중...")

        output_dir = Path("output")

        files = pdf_to_images(
            pdf_path,
            output_dir
        )

        self.label.setText(
            f"{len(files)}개 페이지 저장 완료"
        )

        QMessageBox.information(
            self,
            "완료",
            f"{len(files)}개 이미지 저장 완료"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())