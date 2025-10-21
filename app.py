# App Design and Structure

from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QLineEdit, QComboBox, QDateEdit, QTableWidget, QVBoxLayout, QHBoxLayout, QMessageBox, QHeaderView, QTableWidgetItem
from PyQt6.QtCore import Qt, QDate


# creating the class

class ExpenseApp(QWidget):
    def __init__(self):
        super().__init__() #initialize the parent class which is QWidget
        self.settings() #calling the settings method to set up the app window. this is done after defining settings method
        self.initUI() # calling the initUI method to set up the user interface after defining initUI method
    
    def settings(self):# anytime i am referring to my app because we are inheriting QWidget i can refer to my app as self.
        self.setGeometry(300, 300, 550, 500) #setGeometry is a method of QWidget. takes a x, y where do you want the window to appear on your screen. and its also takes width and height
        self.setWindowTitle("Penny Drop") #setWindowTitle is also a method of QWidget. Name of the app

    # Design
    def initUI(self):# initialise UI and create objects for everything you want to see in an application
        # Create all objects 
        self.date_box = QDateEdit()
        self.date_box.setDate(QDate.currentDate())  # Set current date as default
        self.dropdown = QComboBox() # for cateogories like rent, food, groceries
        self.amount = QLineEdit() # for entering the amount spent
        self.description = QLineEdit() # for entering description of the expense
        self.add_button = QPushButton("Add Expense") # button to add expense
        self.delete_button = QPushButton("Delete Expense") # button to delete selected expense

        self.table = QTableWidget(0,5) # table to display expenses with 0 rows and 5 columns
        self.table.setHorizontalHeaderLabels(["ID", "Date", "Category", "Amount", "Description"])

        # edit table width
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch) # stretch to fit the window


        # Add widgets to layout (Row/Column)
        self.setup_layout() # after defining setup_layout method we can call it here to set up the layout

    def setup_layout(self):
        master = QVBoxLayout() # main vertical layout
        row1 = QHBoxLayout() # first row layout
        row2 = QHBoxLayout() # second row layout
        row3 = QHBoxLayout() # third row layout

        # Row 1 what do you want to see in row one
        row1.addWidget(QLabel("Date"))
        row1.addWidget(self.date_box)
        row1.addWidget(QLabel("Category"))
        row1.addWidget(self.dropdown)

        # Row 2 what do you want to see in row two
        row2.addWidget(QLabel("Amount"))
        row2.addWidget(self.amount)
        row2.addWidget(QLabel("Description"))
        row2.addWidget(self.description)    

        row3.addWidget(self.add_button) # add button to row 2
        row3.addWidget(self.delete_button) # delete button to row 2

        # now we need to add 2 layouts
        master.addLayout(row1)
        master.addLayout(row2)
        master.addLayout(row3)  # Changed from addWidget to addLayout since row3 is a QHBoxLayout
        master.addWidget(self.table)

        self.setLayout(master) # set the main layout of the app to master layout



   