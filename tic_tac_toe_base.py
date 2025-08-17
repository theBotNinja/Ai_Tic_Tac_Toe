import random
import csv

GameLoop = True
player1 = True
player2 = False
board = [0]*9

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

player1_log = []
player2_log = []

while GameLoop:
    #player with token
    print("------------------")
    print(*board[:3])
    print(*board[3:6])
    print(*board[6:9])
    print("------------------")
    try :
        idx = random.choice([i for i in range(9) if board[i]==0])
    except:
        print("Draw")
        GameLoop = False
        with open(f'player1_records.csv', 'a', newline='') as csvfile:
            data = player1_log
            writer = csv.writer(csvfile)
            writer.writerows(data)

        with open(f'player-1_records.csv', 'a', newline='') as csvfile:
            data = player2_log            
            writer = csv.writer(csvfile)
            writer.writerows(data)
        continue
    if player1:
        player1_log.append([
               board[0],
               board[1],
               board[2],
               board[3],
               board[4],
               board[5],
               board[6],
               board[7],
               board[8],
               idx
           ])
        board[idx] = 1
    else:
        player2_log.append([
               board[0],
               board[1],
               board[2],
               board[3],
               board[4],
               board[5],
               board[6],
               board[7],
               board[8],
               idx
           ])
        board[idx] = -1
    player1 ,player2 = player2,player1
    #check win
    result = check(board)
    if result:
        GameLoop = False
        print(result)    
        with open(f'player{result}_records.csv', 'a', newline='') as csvfile:
            if result == -1:
                data = player2_log
            else:
                data = player1_log
            writer = csv.writer(csvfile)
            
            writer.writerows(data)