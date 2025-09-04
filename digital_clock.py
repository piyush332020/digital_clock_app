# ===========================================================================================#
#                                   pyqt5 digital clock
# ===========================================================================================#
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow,QWidget,QPushButton,QVBoxLayout,QLabel
from PyQt5.QtCore import QTimer, QTime, Qt
#for font import
from PyQt5.QtGui import QFont,QFontDatabase


class mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.label=QLabel(self)
        self.timer=QTimer(self)
        
        self.initui()
        
    def initui(self):
        self.setWindowTitle("digital clock")
        vbox=QVBoxLayout()  #vertical box layout
        vbox.addWidget(self.label)
        
    #=========================center the layout========================#
        
        central_widget=QWidget() # Create a central widget
        central_widget.setLayout(vbox) # Set the layout to the central widget
        self.setCentralWidget(central_widget) # Set the central widget of the main window because QMainWindow needs a central widget
        #QmainWindow cant acess layout directly so we need to create a central widget

#========================Adding the font========================#

        font_id=QFontDatabase.addApplicationFont("DS-DIGIT.TTF") # Load the custom font
        font_family=QFontDatabase.applicationFontFamilies(font_id)[0] # Get the font family name [0] is used to get the first font family if multiple are available
        my_font=QFont(font_family,150) # Create a QFont object with the custom font and size 150
        self.label.setFont(my_font) # Set the font of the label to the custom font



        self.setLayout(vbox)  # Set the layout to the main window
        self.label.setAlignment(Qt.AlignCenter)  # Center align the label text
        self.setStyleSheet(""" 
                QMainWindow {
                    background-color: black;
                }
                QLabel {
                    color: lime;
                    font-size: 40px;
                }
                """) # Set the stylesheet for the main window and label

        
        self.timer.timeout.connect(self.showtime)  # Connect the timer's timeout signal to the showtime method
        self.timer.start(1000) # Start the timer to update every second (1000 milliseconds)
        self.showtime()  # Initial call to display the time immediately when the application starts
        
    def showtime(self):
        current_time=QTime.currentTime() # Get the current time with currentTime() method
        label_time=current_time.toString('hh:mm:ss AP') # Format the time as hh:mm:ss AM/PM
        self.label.setText(label_time)
        
    
    
    
def main():
    app=QApplication(sys.argv)
    Window=mainwindow()
    Window.show()
    sys.exit(app.exec_())
if __name__=="__main__":
    main()