import random
import csv
import msvcrt
import pickle
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def userInput():
    return str(msvcrt.getch())[-2]

def check(board):
    if board[0] == board[1] and board[1] == board[2]:
        return board[0]
    elif board[3] == board[4] and board[4] == board[5]:
        return board[3]
    elif board[6] == board[7] and board[7] == board[8]:
        return board[6]
    elif board[0] == board[3] and board[3] == board[6]:
        return board[6]
    elif board[1] == board[4] and board[4] == board[7]:
        return board[1]
    elif board[2] == board[5] and board[5] == board[8]:
        return board[2]
    elif board[0] == board[4] and board[4] == board[8]:
        return board[0]
    elif board[6] == board[4] and board[4] == board[2]:
        return board[6]
    return 0
AiPlayer1 = None
AiPlayer2 = None
with open("DTmodel2.model","rb") as file:
    AiPlayer2 = pickle.loads(file.read())
with open("DTmodel.model","rb") as file:
    AiPlayer1 = pickle.loads(file.read())


class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def displayBoard(board):
    print(f"{bcolors.BOLD}\t --> BOARD <--\t\n\t{bcolors.ENDC}",end="")
    for i in range(9):
        if board[i] == -1:
            print(f"{bcolors.OKGREEN}  O  {bcolors.ENDC}",end="")
        elif board[i] == 1:
            print(f"{bcolors.FAIL}  X  {bcolors.ENDC}",end="")
        else:
            print("  _  ",end="")
        if (i+1)%3==0:
            print("\n\t",end="")
    print(f"{bcolors.BOLD} ______________{bcolors.ENDC}")

class RealWorldData:
    def __init__(self):
        self.player1 = list()
        self.player2 = list()
    
    def add(self,board,key,player):
        copyBoard = list(board)
        copyBoard.append(key)
        if player == 1:
            self.player1.append(copyBoard)
        else:
            self.player2.append(copyBoard)
    
    def saveDataForPlayer1(self):
        with open("RealWorldDataPlayer1.csv","a", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(self.player1)
        print(self.player1)

    def saveDataForPlayer2(self):
        with open("RealWorldDataPlayer2.csv","a", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(self.player2)

FILE_OBJ = RealWorldData()
print(f"""{bcolors.BOLD}{bcolors.OKBLUE}
\tWelcome to TicTacToe\t\t\n{bcolors.ENDC}{bcolors.BOLD}
\t\tplay as PLAYER_1  -->  A
\t\tplay as PLAYER_2  -->  B
\t\tLet AI play       -->  C
\t\tTwo player mode   -->  D
{bcolors.ENDC}{bcolors.OKCYAN}
\tpress any other key to exit{bcolors.ENDC}
""")
GameMode = userInput()
if GameMode not in ["a","b","c","d"]:
    exit()
clear()
GameLoop=True
player1 = [True,"user"]
player2 = [False,"user"]
if GameMode == "a":
    player1 = [True,"user"]
    player2 = [False,"ai"]
elif GameMode == 'b':
    player1 = [True,"ai"]
    player2 = [False,"user"]
elif GameMode == 'c':
    player1 = [True,"ai"]
    player2 = [False,"ai"]
board = [0]*9

while GameLoop:
    #Display board
    displayBoard(board)
    #player time
    validMoves = [i for i in range(9) if board[i]==0]
    if not validMoves:
        FILE_OBJ.saveDataForPlayer1()
        FILE_OBJ.saveDataForPlayer2()
        print("\tdraw")
        print("\n\n e to Exit & Any Other Key Restart Game")
        restart  = userInput()
        if restart == "e":
            break
        else:
            board = [0]*9
            player1[0],player2[0] = True,False
            clear()
            continue
    if player1[0] and player1[1]=="user":
        key = int(userInput())-1
        while key not in validMoves:
            key = int(userInput())
        FILE_OBJ.add(board,key,1)
        board[key] = 1
    elif player1[0] and player1[1]=="ai":
        key = list(AiPlayer1.predict([board]))[0]
        if key not in validMoves and len(validMoves):
            key = random.choice(validMoves)
        FILE_OBJ.add(board,key,1)
        board[key] = 1
    elif player2[0] and player2[1]=="user":
        key = int(userInput())-1
        while key not in validMoves:
            key = int(userInput())
        FILE_OBJ.add(board,key,2)
        board[key] = -1
    elif player2[0] and player2[1]=="ai":
        key = list(AiPlayer2.predict([board]))[0]
        if key not in validMoves and len(validMoves):
            key = random.choice(validMoves)
        FILE_OBJ.add(board,key,2)
        board[key] = -1
    #turn
    player1[0],player2[0] = player2[0],player1[0]

    Result = check(board)
    if Result:
        clear()
        displayBoard(board)
        if Result == 1:
            FILE_OBJ.saveDataForPlayer1()
            print(f"\t{bcolors.FAIL}X{bcolors.ENDC} wins :){bcolors.BOLD}{bcolors.ENDC}")
        else:
            FILE_OBJ.saveDataForPlayer2()
            print(f"\t{bcolors.OKGREEN}O{bcolors.ENDC} wins :){bcolors.BOLD}{bcolors.ENDC}")
        print("\n\n e to Exit & Any Other Key Restart Game")
        restart  = userInput()
        if restart == "e":
            break
        else:
            board = [0]*9
            player1[0],player2[0] = True,False
    clear()
