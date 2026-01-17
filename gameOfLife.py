#!/usr/bin/env python3
###############################################################################
#
#  @file  gameOfLife.py
#
#  @brief Python implementation of Game of Life. (Qt version)
#
#  @copyright Copyright(c) 2026 Purple Monkey Software. All rights reserved
#
###############################################################################

import random
import sys
import time
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *


PROG_NAME = "Game of Life"
PROG_VERS = "v0.1"
PROG_COPYRIGHT = "2021"
PROG_OWNER = "Purple Monkey Software"

# some constants
NUM_ROWS = 48
NUM_COLS = 96
CELL_LIVE = 1
CELL_DEAD = 0

STATE_IDLE = 0
STATE_LIVE = 1
STATE_TEXT = [ "Idle", "Live" ]
BUTTON_TEXT = [ "Go", "Pause" ]

class GameOfLife(QMainWindow):

    def __init__(self):
        super().__init__()

        self.state = STATE_IDLE
        self.board = []
        self.updatedBoard = [None] * (NUM_ROWS * NUM_COLS)
        self.timerInterval = 50 # msecs
        self.counter = 0

        # create buttons
        self.Button = QPushButton()
        self.Button.setText(BUTTON_TEXT[self.state])
        self.Button.setStyleSheet("background-color : gray")
        self.Button.clicked.connect(self.onButton)
        self.Reset = QPushButton()
        self.Reset.setText("Reset")
        self.Reset.setStyleSheet("background-color : gray")
        self.Reset.clicked.connect(self.onReset)

        # set up grid
        grid = QGridLayout()
        self.cell = []
        for i in range(NUM_ROWS):
            for j in range(NUM_COLS):
                label = QLabel()
                self.cell.append(label)
                grid.addWidget(label, i, j)

#        grid.addWidget(self.Button, NUM_ROWS + 1, NUM_COLS + 1)
#        grid.addWidget(self.Reset, NUM_ROWS + 2, NUM_COLS + 1)

        # main window
        vbox = QVBoxLayout()
        vbox.addLayout(grid)
        vbox.addWidget(self.Button, alignment=Qt.AlignCenter)
        vbox.addWidget(self.Reset, alignment=Qt.AlignCenter)
        widget = QWidget(self)
        widget.setLayout(vbox)
        self.setCentralWidget(widget)
        self.setStyleSheet("background-color: black")
        self.statusBar().setStyleSheet("background-color : gray")
        self.statusBar().showMessage(STATE_TEXT[self.state])

        # set up timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.onTimer)

        # intialize the board
        self.initBoard()
        self.drawBoard()

        self.setGeometry(300, 300, 350, 300)
        self.setWindowTitle(PROG_NAME)
        self.show()

    def updateStatusBar(self):
        self.statusBar().showMessage(STATE_TEXT[self.state])

    def findNumNeighbors(self, row, col):
        numNeighbors = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if ((i == 0) and (j == 0)):
                    continue
                else:
                    chkRow = row + i
                    if (chkRow < 0):
                        chkRow += NUM_ROWS
                    elif (chkRow >= NUM_ROWS):
                        chkRow -= NUM_ROWS
                    chkCol = col + j
                    if (chkCol < 0):
                        chkCol += NUM_COLS
                    elif (chkCol >= NUM_COLS):
                        chkCol -= NUM_COLS
                if (self.board[chkRow*NUM_COLS+chkCol] == CELL_LIVE):
                    numNeighbors += 1
        return numNeighbors

    def updateBoard(self):
#        start = time.time()
        for i in range(NUM_ROWS):
            for j in range(NUM_COLS):
                numNeighbors = self.findNumNeighbors(i, j)
                if (self.board[i*NUM_COLS+j] == CELL_LIVE) and ((numNeighbors < 2) or (numNeighbors > 3)):
                    self.updatedBoard[i*NUM_COLS+j] = CELL_DEAD
                elif (self.board[i*NUM_COLS+j] == CELL_DEAD) and (numNeighbors == 3):
                    self.updatedBoard[i*NUM_COLS+j] = CELL_LIVE
                else:
                    self.updatedBoard[i*NUM_COLS+j] = self.board[i*NUM_COLS+j]
        self.board = list(self.updatedBoard)
#        end = time.time()
#        print ("update: " + str(end -start) + " secs")

        
    def initBoard(self):
        for i in range(NUM_ROWS):
            for j in range(NUM_COLS):
                rndNum = random.randrange(100)
                if (rndNum & 1):
                    self.board.append(CELL_LIVE)
                else:
                    self.board.append(CELL_DEAD)
        self.updateBoard()

    def drawBoard(self):
#        start = time.time()
        for i in range(NUM_ROWS):
            for j in range(NUM_COLS):
                if (self.board[i*NUM_COLS+j] == CELL_LIVE):
                    self.cell[i*NUM_COLS+j].setText('<font color="purple">▓</font>')
                else:
                    self.cell[i*NUM_COLS+j].setText(' ')
#        end = time.time()
#        print ("draw: " + str(end -start) + " secs")

    def shootGliderGun(self):
        self.board[0 * NUM_COLS + 1] = CELL_LIVE
        self.board[1 * NUM_COLS + 2] = CELL_LIVE
        self.board[2 * NUM_COLS + 0] = CELL_LIVE
        self.board[2 * NUM_COLS + 1] = CELL_LIVE
        self.board[2 * NUM_COLS + 2] = CELL_LIVE
        self.board[0 * NUM_COLS + 0] = CELL_DEAD
        self.board[0 * NUM_COLS + 2] = CELL_DEAD
        self.board[1 * NUM_COLS + 0] = CELL_DEAD
        self.board[1 * NUM_COLS + 1] = CELL_DEAD
    
    def onTimer(self):
        self.counter += 1
        if (self.counter == 100):
            self.shootGliderGun()
            self.counter = 0
#            self.onReset
#            return
        self.updateBoard()
        self.drawBoard()

    def onButton(self):
        if (self.state == STATE_IDLE):
            self.timer.start(self.timerInterval)
            self.state = STATE_LIVE
        else:
            self.timer.stop()
            self.state = STATE_IDLE
        self.Button.setText(BUTTON_TEXT[self.state])
        self.updateStatusBar()
    
    def onReset(self):
        if (self.state == STATE_LIVE):
            self.timer.stop()
        del self.board[:]
        self.counter = 0
        self.initBoard()
        self.drawBoard()
        if (self.state == STATE_LIVE):
            self.timer.start(self.timerInterval)

def main():
    app = QApplication(sys.argv)
    ex = GameOfLife()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
