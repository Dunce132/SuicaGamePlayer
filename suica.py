import pygame
import random

class SuicaBoard:
    """
    implementation list:
    - drawing the board
    - game logic, such as game over
    - random fruit chooser
    - score keeper
    - fruit list

    this file will play the game, player agent will eventually become the reinforcement learning model
    """
    def __init__(self):
        self.fruits_on_board = list()
        self.board_dim = set()
        self.game_over = False
        self.score = 0
        pass

    """
    Draws the board + fruits at their respective locations, hopefully it isnt too inefficient
    """
    def draw(self):
        pass

    """
    Main runner functiion for the game
    """
    def play(self):
        pass


    """
    Generates a random fruit
    """
    def gen_fruit(self):
        pass
    

    """
    Checks if the game has ended
    """
    def game_over(self):
        pass
    
    """
    Merges fruit if they are the same
    if it touches:
        is it the same? -> can be checked w/ helper function from the fruit, reference fruit for now but eventually need to check if any fruit needs to be merged
        if yes:
            merge at the middle point between fruits
            increment poihnts
        if no:
            ignore and bounce
    """
    def merge(self):
        pass

    