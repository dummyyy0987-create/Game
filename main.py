from tic_tac_toe import play, TicTacToe
from players import HumanPlayer, AIPlayer

def main():
    x_player = HumanPlayer('X')
    o_player = AIPlayer('O')
    t = TicTacToe()
    play(t, x_player, o_player)

if __name__ == '__main__':
    main()
