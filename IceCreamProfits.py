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

import numpy as np

class IceCreamProfitsWindow(QMainWindow):
    def __init__(self):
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

    def open_file_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open CSV file",
            "",
            "CSV files (*.csv);;All files (*)",
        )
        if file_path:
            self.load_csv_file(file_path)

    def show_about_window(self):
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def load_csv_file(self, file_path):
        self.temperature_data.clear()
        self.revenue_data.clear()

        with open(file_path, 'r') as csv_file:
            header = csv_file.readline().strip().split(',')
            temp_index = header.index('Temperature')
            revenue_index = header.index('Revenue')

            for line in csv_file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                self.temperature_data.append(float(parts[temp_index]))
                self.revenue_data.append(float(parts[revenue_index]))

        self.draw_final_graph_and_trendline()

    def plot_placeholder(self) -> None:
        self.axes.clear()
        self.axes.plot([0, 1], [0, 1], linestyle="--")
        self.axes.set_title("Plot preview")
        self.canvas.draw()
        self.axes.spines['top'].set_visible(False)
        self.axes.spines['right'].set_visible(False)        

    def draw_final_graph_and_trendline(self):
        self.axes.clear()
        self.axes.scatter(self.temperature_data, self.revenue_data, color='blue', label='Data Points', s = 1)
        self.axes.set_title('Ice Cream Revenue vs Temperature')
        self.axes.set_xlabel('Temperature (°C)')
        self.axes.set_ylabel('Revenue')
        self.axes.spines['top'].set_visible(False)
        self.axes.spines['right'].set_visible(False)

        slope, intercept = np.polyfit(self.temperature_data, self.revenue_data, 1)
        x_min = min(self.temperature_data)
        x_max = max(self.temperature_data)
        trend_x = [x_min, x_max]
        trend_y = [slope * x + intercept for x in trend_x]

        sign = '+' if intercept >= 0 else '-'
        equation_text = f"y = {slope:.2f}x {sign} {abs(intercept):.2f}"
        self.axes.plot(trend_x, trend_y, color = 'red', label = equation_text)
        self.axes.legend()

        self.canvas.draw()


def main():
    app = QApplication([])
    window = IceCreamProfitsWindow()
    window.show()
    app.exec()


if __name__ == "__main__":
    main()