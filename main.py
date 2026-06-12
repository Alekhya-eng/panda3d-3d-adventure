from direct.showbase.ShowBase import ShowBase

class AdventureGame(ShowBase):
    def __init__(self):
        super().__init__()
        self.disableMouse()
        self.setBackgroundColor(0.1, 0.1, 0.15, 1)

game = AdventureGame()
game.run()
