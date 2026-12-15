class MusicPlayer:
    def __init__(self, name):
        self.name = name

    def play(self):
        print(f"Playing music on {self.name}")

class Spotify(MusicPlayer):
    def __init__(self, name):
        super().__init__(name)

    def play(self):
        print(f"Playing Spotify music on {self.name}")

if __name__ == "__main__":
    player = MusicPlayer("Generic Player")
    spotify = Spotify("Spotify App")

    player.play()  
    spotify.play()  
        