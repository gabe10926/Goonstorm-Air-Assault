from updatedgoon import Game
import os

class Save():
    def __init__(self, game):
        self.game = game
        self.game_data = {}
        self.load("save_game_data.txt")
        

    def save(self,file):
        ##checks if the current score is higher than the high score
        current_score = self.game.score 
        saved_high_score = self.game_data.get("score", 0)
        if current_score > saved_high_score:
            self.game_data["score"] = self.game.score ##updates the score in the dict to the current high score

        score = self.game_data["score"] ## sets the variable score to the value of score inside the dict

        with open(file, 'w') as file: ## opens the file
            file.write(f"{score}") ## writes to score to the file

    def load(self, file):
        if os.path.exists(file):  ## sees if the file exists it always does so theres no else statement
            with open(file, 'r') as file:  ## opens the file
                score_value = int(file.read().strip()) ## scrapes the fiel for the score and sets score value to that
                self.game_data["score"] = score_value  ## sets the value of score in the dictionary to score_value

        

