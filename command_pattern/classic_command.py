from abc import ABC, abstractmethod


class Command(ABC):

    @abstractmethod
    def execute(self):
        pass

class Light:
    def on(self):
        print("Light is on")

class LightOnCommand(Command):

    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.on()


class GarageDoor:
    def up(self):
        print("Garage door opened")

    def down(self):
        print("Garage door goes down")

    def stop(self):
        print("Garage door stopped")

    def light_on(self):
        print("Light on for garage door")

    def light_off(self):
        print("Light off for garage door")


class GarageDoorOpenCommand(Command):

    def __init__(self, garage_door: GarageDoor):
        self.garage_door = garage_door

    def execute(self):
        self.garage_door.up()

class NoCommand(Command):

    def execute(self):
        pass

class SimpleRemoteControl:

    def __init__(self):
        self.slot = NoCommand()

    def set_command(self, command: Command):
        self.slot = command

    def press_button(self):
        self.slot.execute()

remote  = SimpleRemoteControl()
light = Light()
garage_door = GarageDoor()

light_on_command = LightOnCommand(light=light)
garage_door_open_command = GarageDoorOpenCommand(garage_door)

remote.set_command(light_on_command)
remote.press_button()

remote.set_command(garage_door_open_command)
remote.press_button()
