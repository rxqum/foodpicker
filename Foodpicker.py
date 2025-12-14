import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QRadioButton, QButtonGroup, QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My first gui")
        self.setGeometry(500, 300, 700, 500)
        self.label = QLabel("Pick the food you like", self)
        self.label2 = QLabel("You didn't pick anything", self)
        self.radio1 = QRadioButton("Pizza", self)
        self.radio2 = QRadioButton("Sushi", self)
        self.radio3 = QRadioButton("Hamburger", self)

        self.button_group1 = QButtonGroup(self)

        self.initUI()

    def initUI(self):
        self.label.setGeometry(20, 16, 500, 32)
        self.label2.setGeometry(20, 225, 500, 32)
        self.label.setStyleSheet("font-size: 32px;"
                                 "font-weight: bold;")
        self.label2.setStyleSheet("font-size: 24px;")

        self.setStyleSheet("QRadioButton{"
                           "font-size: 24px;"
                           "}")

        self.radio1.setGeometry(20, 75, 500, 30)
        self.radio2.setGeometry(20, 125, 500, 30)
        self.radio3.setGeometry(20, 175, 500, 30)

        self.button_group1.addButton(self.radio1)
        self.button_group1.addButton(self.radio2)
        self.button_group1.addButton(self.radio3)

        self.radio1.toggled.connect(self.radio_button_changed)
        self.radio2.toggled.connect(self.radio_button_changed)
        self.radio3.toggled.connect(self.radio_button_changed)


    def radio_button_changed(self):
        radio_button = self.sender()
        if radio_button.isChecked():
            self.label2.setText(f"{radio_button.text()} was selected")
        else:
            pass




def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

