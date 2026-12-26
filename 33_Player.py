# 33_Player.py
# Description: Demonstrates class and instance variables by tracking the number of created players
# Author: Kushal Karre
# Date: 2026-12-25

'''
Create a class Player with:
• a class variable player_count
• instance variables name and level
Track how many players were created.
'''

class Player :

    player_count = 0

    def __init__(self, name, level):
        self.name = name
        self.level = level


player1 = Player('Kushal',3)
player2 = Player('Shubham',1)
player3 = Player('Prashant',5)

