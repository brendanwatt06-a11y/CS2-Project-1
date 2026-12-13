import csv
from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtCore import QTimer
from gui import Ui_MainWindow



class Gui(QMainWindow, Ui_MainWindow):

    file_name = 'voted_list.csv'

    def __init__(self) -> None:
        ''' Initialize the GUI and set up the main window. '''
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(400, 400)
        self.status_label.setText('Enter your eight digit ID number')
        self.submit_button.clicked.connect(self.get_id_vote)

    def get_id_vote(self) -> None:
        '''Get the voter ID and their selected vote, validate the ID as correct and that they haven't voted yet, and write the ID and vote to a CSV file.'''
        self.__voter_id = self.ID_input.text().strip()
        self.__checked_ids = self.get_voted_ids()
        if self.__voter_id == "":
            self.status_label.setStyleSheet('color: red;')
            self.status_label.setText('Please enter a valid ID.')
        elif not self.__voter_id.isdigit():
            self.status_label.setStyleSheet('color: red;')
            self.status_label.setText('ID must be only numbers.')
        elif len(self.__voter_id) != 8:
            self.status_label.setStyleSheet('color: red;')
            self.status_label.setText('ID must be eight numbers long')
        elif self.__voter_id in self.__checked_ids:
            self.status_label.setStyleSheet('color: red;')
            self.status_label.setText('This ID has already voted.')
        else:
            try:
                if self.jane_radio.isChecked():
                    self.__vote = 'jane'
                    with open(self.file_name, 'a', newline='') as file:
                        writer = csv.writer(file)
                        writer.writerow([self.__voter_id, self.__vote])
                        self.submit_button.setEnabled(False)
                    self.__jane_count = self.get_vote_count()[0]
                    self.status_label.setStyleSheet('color: blue;')
                    self.status_label.setText(f'Vote submitted\nTotal Votes for Jane: {self.__jane_count}')
                    QTimer.singleShot(3000, self.clear)

                elif self.john_radio.isChecked():
                    self.__vote = 'john'
                    with open(self.file_name, 'a', newline='') as file:
                        writer = csv.writer(file)
                        writer.writerow([self.__voter_id, self.__vote])
                        self.submit_button.setEnabled(False)
                    self.__john_count = self.get_vote_count()[1]
                    self.status_label.setStyleSheet('color: blue;')
                    self.status_label.setText(f'Vote submitted\nTotal Votes for John: {self.__john_count}')
                    QTimer.singleShot(3000, self.clear)
                else:
                    self.status_label.setStyleSheet('color: red;')
                    self.status_label.setText('Please select a candidate.')
            except FileNotFoundError as FNFE:
                self.status_label.setStyleSheet('color: red;')
                self.status_label.setText('File Not Found')

    def get_voted_ids(self) -> list:
        '''Read the CSV file and return a list of IDs that have voted already.'''
        self.__voted_ids = []
        with open(self.file_name, 'r', newline='') as file:
            reader = csv.reader(file)
            for row in reader:
                if row and row[0]:
                    self.__voted_ids.append(row[0])
        return self.__voted_ids

    def get_vote_count(self) -> tuple:
        '''Read the CSV file and return total votes for the candidates.'''
        self.__jane_count = 0
        self.__john_count = 0
        with open(self.file_name, 'r', newline='') as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) < 2:
                    continue
                if row[1] == 'jane':
                    self.__jane_count += 1
                elif row[1] == 'john':
                    self.__john_count += 1
        return self.__jane_count, self.__john_count

    def clear(self) -> None:
        '''Clear the input fields and sets the status label to default message.'''
        self.ID_input.clear()
        self.jane_radio.setAutoExclusive(False)
        self.john_radio.setAutoExclusive(False)
        self.jane_radio.setChecked(False)
        self.john_radio.setChecked(False)
        self.jane_radio.setAutoExclusive(True)
        self.john_radio.setAutoExclusive(True)
        self.status_label.setStyleSheet('color: black;')
        self.status_label.setText('Enter your eight digit ID number')
        self.submit_button.setEnabled(True)
        
