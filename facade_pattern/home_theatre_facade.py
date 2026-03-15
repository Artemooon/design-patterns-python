import time


class Tunner:

    def __init__(self, amplifier: "Amplifier"):
        self.amplifier = amplifier

    def on(self):
        print("Tunner is on")

    def off(self):
        print("Tunner is off")


class DvdPlayer:

    def on(self):
        print("DvdPlayer is on")

    def off(self):
        print("DvdPlayer is off")

    def eject(self):
        print("DvdPlayer ejected")

    def pause(self):
        print("DvdPlayer paused")

    def play(self, movie_name: str):
        print("DvdPlayer playing", movie_name)

class Amplifier:

    def __init__(self, dvd_player: DvdPlayer):
        self.dvd_player = dvd_player

    def on(self):
        print("Amplifier is on")

    def off(self):
        print("Amplifier is off")

    def set_dvd(self, dvd_player: DvdPlayer):
        print("Amplifier Setting dvd", dvd_player.__str__())

    def set_volume(self, volume_level: int):
        print("Amplifier volume set to: ", volume_level)

class PopcornPopper:

    def on(self):
        print("Popcorn popper is on")

    def off(self):
        print("Popcorn popper is off")

    def pop(self):
        print("Popcorn popper popping")

class HomeTheaterFacade:
    def __init__(self, amplifier: Amplifier, dvd_player: DvdPlayer, popcorn_popper: PopcornPopper):
        self.amplifier = amplifier
        self.dvd_player = dvd_player
        self.popcorn_popper = popcorn_popper

    def watch_movie(self, movie_name: str):
        print("Get ready to watch the movie")
        self.popcorn_popper.on()
        self.popcorn_popper.pop()
        self.amplifier.on()
        self.amplifier.set_dvd(self.dvd_player)
        self.amplifier.set_volume(30)
        self.dvd_player.on()
        self.dvd_player.play(movie_name)


    def end_movie(self):
        print("Shutting movie for home theatre")
        self.popcorn_popper.off()
        self.amplifier.off()
        self.dvd_player.eject()
        self.dvd_player.off()


dvd_player = DvdPlayer()
amplifier = Amplifier(dvd_player=dvd_player)
popcorn_popper = PopcornPopper()

home_theatre = HomeTheaterFacade(amplifier=amplifier, dvd_player=dvd_player, popcorn_popper=popcorn_popper)

home_theatre.watch_movie("Cars 2")
time.sleep(2)
home_theatre.end_movie()
