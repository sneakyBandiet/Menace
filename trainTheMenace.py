import json
import random
import os
"""
gets the nex tversion of trainings data
"""
def get_next_version_trainingdata(base="menaceOfSociety", ext="json"):
    version = 0
    while True:
        filename = f"{base}_v{version}.{ext}"
        if not os.path.exists(filename):
            return filename
        version += 1
"""
gets, i think, the latest version of training data
"""
def get_latest_trainingdata(base="menaceOfSociety", ext="json"):
    version = 0
    latest = None
    while True:
        filename = f"{base}_v{version}.{ext}"
        if not os.path.exists(filename):
            break
        latest = filename
        version += 1
    return latest

"""
loads the json trainings data
"""
def load_menace_data(filename):
    try:
        with open(filename, "r") as f:
            raw = json.load(f)
        fixed = {}
        for board, moves in raw.items():
            # convert inner keys to int, values to float
            fixed[board] = {int(k): float(v) for k, v in moves.items()}
        return fixed
    except FileNotFoundError:
        return {}
    
"""
train with random moves, because it stupid to train him only with human player (me)
"""
def train_menace_with_random_moves(episodes=10000, initial_data=None):
    matchboxes = initial_data if initial_data else {} #menace' strategy data
    for _ in range(episodes): # run training episodes times (x times)
        board = empty_board()
        history = [] #tracks menace decision making for later reward/punishment
        player = 'x' # x = menace, o = random opponent, MENACE always starts!
        while True:
            if player == 'x':
                if board not in matchboxes:
                    matchboxes[board] = create_matchbox() # board state not seen before -> create new matchbox
                move = select_move(matchboxes, board)
                history.append((board, move)) #save decision of menace
            else:
                move = random.choice(available_moves(board))
            board = make_move(board, move, player)
            winner = check_winner(board)
            if winner:
                break
            player = 'o' if player == 'x' else 'x'
        matchboxes = update_strategy(matchboxes, history, winner)        
    # Clean up: set impossible moves to 0
    cleaned = {}
    for board, moves in matchboxes.items():
        cleaned[board] = {i: (moves[i] if board[i] == '-' else 0) for i in range(9)}
    return cleaned

"""
returns "---------"
"""
def empty_board():
    return '-' * 9

"""
create new matchbox with equal weights for all positions,
so 9 fields with 1/9 = 0.111 weight each
"""
def create_matchbox():
    return {i: 0.111 for i in range(9)}

"""
prints format in 3x3 grid
"""
def print_board(board):
    for i in range(0, 9, 3):
        print(' '.join(board[i:i+3]))
    print()

"""
Select a move based on the current board state using the matchbox strategy based on sampling from a probability distribution.
Like roulette wheel selection, but higher weights have higher chance of being selected.
P(move i) = weight[i] / total weight of all available moves.
"""
def select_move(matchboxes, board):
    moves = matchboxes.get(board, create_matchbox())
    total = sum(moves[i] for i in available_moves(board)) #sum of WEiGHTS of all available moves
    if total == 0:
        return random.choice(available_moves(board)) #no moves? return random one available move
    r = random.uniform(0, total) #pick number between 0 and total weights (Dart auf Zahlenstrahl)
    upto = 0
    for i in available_moves(board): #find in which intervall the random number falls.
        upto += moves[i]
        if upto >= r:
            return i
    return random.choice(available_moves(board)) #fallback, should not happen. in case of rounding errors. 

def update_strategy(matchboxes, history, winner):
    if winner == 'x': #menace wins
        reward = 0.1
    elif winner == 'o': #menace loses
        reward = -0.1
    else: #draw, I reward menace a little bit, because draws are better than losses
        reward = 0.05    
    for board, move in history:
            matchboxes[board][move] = max(0, matchboxes[board][move] + reward) #add punishment/reward to the responding move of a specific board state.
    return matchboxes

"""
Return a list of available moves on the board
"""
def available_moves(board):
    tempboard = [i for i, c in enumerate(board) if c == '-']
    print(tempboard)
    return tempboard

def make_move(board, pos, player):
    return board[:pos] + player + board[pos+1:]

def check_winner(board):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != '-':
            return board[a]
    if '-' not in board:
        return 'draw'
    return None

def play_and_train_against_menace(matchboxes):
    board = empty_board()
    history = []
    player = 'x'
    print("You are O. Board positions are 0-8 (left to right, top to bottom):")
    print_board(board)
    while True:
        if player == 'x':
            if board not in matchboxes:
                matchboxes[board] = create_matchbox()
            move = select_move(matchboxes, board)
            print(f"MENACE (X) chooses position {move}")
            history.append((board, move))
        else:
            valid = False
            while not valid:
                try:
                    move = int(input("Your move (0-8): "))
                    if move in available_moves(board):
                        valid = True
                    else:
                        print("Invalid move. Try again.")
                except ValueError:
                    print("Please enter a number between 0 and 8.")
        board = make_move(board, move, player)
        print_board(board)
        winner = check_winner(board)
        if winner:
            if winner == 'draw':
                print("It's a draw!")
            else:
                print(f"{winner.upper()} wins!")
            break
        player = 'o' if player == 'x' else 'x'
    # Train MENACE with this game
    matchboxes = update_strategy(matchboxes, history, winner)
    return matchboxes

def save_menace_data(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved MENACE data to {filename}")


if __name__ == "__main__":
    latest_traingdata = get_latest_trainingdata()
    init_trainingsdata = load_menace_data(latest_traingdata) # to start fresh, add:  if latest_traingdata else {}
    menace_data = play_and_train_against_menace(init_trainingsdata) # play one game against menace, return updated trainig data

    #Add this line to train with random moves.
    #menace_data = train_menace_with_random_moves(episodes=10000, initial_data=init_trainingsdata) # further train menace with random games
    #
    filename = get_next_version_trainingdata()
    save_menace_data(filename, menace_data)
    print("Training complete.")

    # ToDO: Visualize one game after training    