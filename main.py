from PyQt6.QtWidgets import QApplication
from logic import Gui
import sys

def main() -> None:
    '''Main function to run the GUI application for voting.'''
    app = QApplication(sys.argv)
    window = Gui()
    window.show()
    sys.exit(app.exec())

if __name__=="__main__":
    main()