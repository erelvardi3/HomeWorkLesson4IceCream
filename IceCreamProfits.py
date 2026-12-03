from pathlib import Path

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from About import About


class IceCreamProfitsWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.temperature_data: list[float] = []
        self.revenue_data: list[float] = []
        self.about_window = About()

        self.setWindowTitle("Ice Cream Profits")
        self.resize(900, 650)
        self.setStyleSheet(
            Path(__file__).with_name("IceCreamStyle.qss").read_text(encoding="utf-8")
        )

        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        button_layout = QHBoxLayout()
        self.load_button = QPushButton("Load CSV")
        self.load_button.clicked.connect(self.open_file_dialog)
        button_layout.addWidget(self.load_button)

        self.about_button = QPushButton("About")
        self.about_button.clicked.connect(self.show_about_window)
        button_layout.addWidget(self.about_button)
        button_layout.addStretch()
        layout.addLayout(button_layout)

        self.figure = Figure()
        self.axes = self.figure.add_subplot(111)
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.toolbar = NavigationToolbar2QT(self.canvas, self)
        self.toolbar.setIconSize(QSize(24, 24))
        self.toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas)

        self.plot_placeholder()

    def open_file_dialog(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open CSV file",
            "",
            "CSV files (*.csv);;All files (*)",
        )
        if file_path:
            self.load_csv_file(file_path)

    def show_about_window(self) -> None:
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def load_csv_file(self, file_path: str) -> None:
        # Load the CSV data into the lists and refresh the graph.
        pass

    def plot_placeholder(self) -> None:
        self.axes.clear()
        self.axes.plot([0, 1], [0, 1], linestyle="--")
        self.axes.set_title("Plot preview")
        self.canvas.draw()

    def draw_final_graph_and_trendline(self) -> None:
        # Draw the data graph and its trendline.
        pass


def main() -> None:
    app = QApplication([])
    window = IceCreamProfitsWindow()
    window.show()
    app.exec()


if __name__ == "__main__":
    main()