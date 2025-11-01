import sys
import random
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QGridLayout
)
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt


cash = 1000
year = 0

alamont_price = 100
bergman_price = 300
halfwell_price = 500

alamont_shares = 0
bergman_shares = 0
halfwell_shares = 0

alamont_history = [alamont_price]
bergman_history = [bergman_price]
halfwell_history = [halfwell_price]

event_text = ""


class StockApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stock Terminal (PySide6 Edition)")
        self.setMinimumSize(700, 600)

        self.init_ui()

    def init_ui(self):
        global cash, year, event_text

        layout = QVBoxLayout(self)

        self.info_label = QLabel()
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.info_label.setStyleSheet("font-size: 14px;")
        layout.addWidget(self.info_label)

        self.entry = QLineEdit("1")
        self.entry.setFixedWidth(100)
        layout.addWidget(self.entry, alignment=Qt.AlignmentFlag.AlignLeft)

        grid = QGridLayout()
        layout.addLayout(grid)

        grid.addWidget(QPushButton("Buy Alamont", clicked=lambda: self.buy("Alamont")), 0, 0)
        grid.addWidget(QPushButton("Sell Alamont", clicked=lambda: self.sell("Alamont")), 0, 1)

        grid.addWidget(QPushButton("Buy Bergman", clicked=lambda: self.buy("Bergman")), 1, 0)
        grid.addWidget(QPushButton("Sell Bergman", clicked=lambda: self.sell("Bergman")), 1, 1)

        grid.addWidget(QPushButton("Buy Halfwell", clicked=lambda: self.buy("Halfwell")), 2, 0)
        grid.addWidget(QPushButton("Sell Halfwell", clicked=lambda: self.sell("Halfwell")), 2, 1)

        skip_button = QPushButton("Skip Year")
        skip_button.setStyleSheet("background-color: orange; font-weight: bold;")
        skip_button.clicked.connect(self.skip_year)
        layout.addWidget(skip_button)

        quit_button = QPushButton("Quit")
        quit_button.setStyleSheet("background-color: red; color: white; font-weight: bold;")
        quit_button.clicked.connect(self.close)
        layout.addWidget(quit_button)

        self.fig, self.ax = plt.subplots(figsize=(5, 3))
        self.canvas = FigureCanvas(self.fig)
        layout.addWidget(self.canvas)

        self.update_labels()

    def update_labels(self):
        global year, cash, alamont_price, bergman_price, halfwell_price
        global alamont_shares, bergman_shares, halfwell_shares, event_text

        info = (
            f"Year: {year}\n"
            f"Cash: ${cash}\n\n"
            f"Alamont: ${alamont_price} ({alamont_shares} shares)\n"
            f"Bergman: ${bergman_price} ({bergman_shares} shares)\n"
            f"Halfwell: ${halfwell_price} ({halfwell_shares} shares)\n\n"
            f"Event: {event_text}"
        )
        self.info_label.setText(info)

    def buy(self, stock):
        global cash, alamont_shares, bergman_shares, halfwell_shares
        global alamont_price, bergman_price, halfwell_price

        try:
            amount = int(self.entry.text())
        except:
            return

        if stock == "Alamont" and cash >= alamont_price * amount:
            cash -= alamont_price * amount
            alamont_shares += amount

        elif stock == "Bergman" and cash >= bergman_price * amount:
            cash -= bergman_price * amount
            bergman_shares += amount

        elif stock == "Halfwell" and cash >= halfwell_price * amount:
            cash -= halfwell_price * amount
            halfwell_shares += amount

        self.update_labels()

    def sell(self, stock):
        global cash, alamont_shares, bergman_shares, halfwell_shares
        global alamont_price, bergman_price, halfwell_price

        try:
            amount = int(self.entry.text())
        except:
            return

        if stock == "Alamont" and alamont_shares >= amount:
            alamont_shares -= amount
            cash += alamont_price * amount

        elif stock == "Bergman" and bergman_shares >= amount:
            bergman_shares -= amount
            cash += bergman_price * amount

        elif stock == "Halfwell" and halfwell_shares >= amount:
            halfwell_shares -= amount
            cash += halfwell_price * amount

        self.update_labels()

    def random_event(self):
        global alamont_price, bergman_price, halfwell_price, event_text

        events = [
            ("Alamont faces a corruption scandal! Prices drop!", ["Alamont"], 0.6, None),
            ("Alamont secures major government contracts! Stock rises!", ["Alamont"], 1.4, None),

            ("Bergman discovers new oil reserves! Stock rises!", ["Bergman"], 1.5, None),
            ("Bergman hit by major oil spill fines! Prices tumble!", ["Bergman"], 0.65, None),

            ("Halfwell launches a new product! Investors cheer!", ["Halfwell"], 1.5, None),
            ("Halfwell’s product recall shocks the market! Stock falls!", ["Halfwell"], 0.7, None),

            ("Illegal gangs from Alamont and Halfwell get into a war over projects! {winner} keeps control!",
             ["Alamont", "Halfwell"], 1.3, 0.7),

            ("Tech partnership between Alamont and Halfwell boosts both!",
             ["Alamont", "Halfwell"], 1.2, None),

            ("Bergman strikes trade deal that hurts Alamont’s exports!",
             ["Bergman", "Alamont"], 1.3, 0.75),

            ("Global recession hits all companies!", ["Alamont", "Bergman", "Halfwell"], 0.7, None),
            ("Market boom raises all ships! Every stock climbs!", ["Alamont", "Bergman", "Halfwell"], 1.25, None),
        ]

        event = random.choice(events)

        if len(event[1]) == 2 and event[3] is not None:
            winner = random.choice(event[1])
            loser = event[1][0] if winner == event[1][1] else event[1][1]
            event_text = event[0].replace("{winner}", winner)

            if winner == "Alamont":
                alamont_price = int(alamont_price * event[2])
                halfwell_price = int(halfwell_price * event[3])
            elif winner == "Halfwell":
                halfwell_price = int(halfwell_price * event[2])
                alamont_price = int(alamont_price * event[3])
        else:
            event_text = event[0]
            for company in event[1]:
                if company == "Alamont":
                    alamont_price = max(1, int(alamont_price * event[2]))
                if company == "Bergman":
                    bergman_price = max(1, int(bergman_price * event[2]))
                if company == "Halfwell":
                    halfwell_price = max(1, int(halfwell_price * event[2]))

    def skip_year(self):
        global year, alamont_price, bergman_price, halfwell_price
        global alamont_history, bergman_history, halfwell_history, event_text

        year += 1
        alamont_price = max(1, int(alamont_price * random.uniform(0.8, 1.3)))
        bergman_price = max(1, int(bergman_price * random.uniform(0.8, 1.3)))
        halfwell_price = max(1, int(halfwell_price * random.uniform(0.8, 1.3)))

        if random.random() < 0.4:
            self.random_event()
        else:
            event_text = "No major events this year."

        alamont_history.append(alamont_price)
        bergman_history.append(bergman_price)
        halfwell_history.append(halfwell_price)

        self.update_labels()
        self.update_plot()

    def update_plot(self):
        self.ax.clear()
        self.ax.plot(alamont_history, label="Alamont", color="blue")
        self.ax.plot(bergman_history, label="Bergman", color="green")
        self.ax.plot(halfwell_history, label="Halfwell", color="red")
        self.ax.set_title("Stock Prices Over Time")
        self.ax.set_xlabel("Year")
        self.ax.set_ylabel("Price ($)")
        self.ax.legend()
        self.canvas.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StockApp()
    window.show()
    sys.exit(app.exec())
