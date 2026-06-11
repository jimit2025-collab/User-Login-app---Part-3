class Game:
    def __init__(self, title, genre):
        self.__title = title
        self.__genre = genre

    def get_info(self):
        return f"{self.__title} ({self.__genre})"

class ConsoleGame(Game):
    def __init__(self, title, genre, console):
        super().__init__(title, genre)
        self.console = console

    def get_info(self):
        return f"{super().get_info()} - Console: {self.console}"

class PCGame(Game):
    def __init__(self, title, genre, min_spec):
        super().__init__(title, genre)
        self.min_spec = min_spec

    def get_info(self):
        return f"{super().get_info()} - Min Spec: {self.min_spec}"

class GameRentalSystem:
    def __init__(self):
        self.__games = []

    def add_game(self, game):
        self.__games.append(game)

    def show_all_games(self):
        print("Games Available for Rent:")
        for game in self.__games:
            print(game.get_info())

rental = GameRentalSystem()
rental.add_game(ConsoleGame("Mario Kart", "Racing", "Nintendo Switch"))
rental.add_game(PCGame("Minecraft", "Sandbox", "4GB RAM, Intel i3"))

rental.show_all_games()