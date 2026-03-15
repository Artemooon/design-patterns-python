class Light:
    def on(self):
        print("Light is on")

    def off(self):
        print("Light is off")

class Stereo:

    def on(self):
        print("Stereo is on")

    def off(self):
        print("Stereo is off")

    def setCd(self):
        print("Cd is added to the stereo")

    def setDvd(self):
        print("Dvd is added to the stereo")

    def setRadio(self):
        print("Radio is enabled for the stereo")

    def setVolume(self, volume: int):
        print(f"Volume set to: {volume}")

class Tv:

    def __init__(self, location: str):
        self.location = location
        self.channel = 0

    def on(self):
        print("Tv is on")

    def off(self):
        print("Tv is off")

    def setInputChannel(self, channel_number: int):
        print(f"Channel number {channel_number} is playing now")

    def setVolume(self, volume: int):
        print(f"Volume set to: {volume}")

class CeilingFan:
    HIGH = 3
    MEDIUM = 2
    LOW = 1
    OFF = 0

    def __init__(self, location: str):
        self.location = location
        self.speed = self.OFF

    def high(self):
        self.speed = self.HIGH
        print(f"{self.location} ceiling fan is on high")

    def medium(self):
        self.speed = self.MEDIUM
        print(f"{self.location} ceiling fan is on medium")

    def low(self):
        self.speed = self.LOW
        print(f"{self.location} ceiling fan is on low")

    def off(self):
        self.speed = self.OFF
        print(f"{self.location} ceiling fan is off")

    def get_speed(self) -> int:
        return self.speed

class RemoteControl:

    def __str__(self):
        final_str = ""
        for command_i in range((len(self.on_commands))):
            command_str = f"slot[{command_i}] on command: {self.on_commands[command_i].__class__.__name__}, off command {self.off_commands[command_i].__class__.__name__}"
            final_str += f"\n {command_str}"

        return final_str

    def __init__(self):
        self.on_commands: list = []
        self.off_commands: list = []
        self.undo_command = lambda: None

        for _ in range(7):
            self.on_commands.append(lambda: None)
            self.off_commands.append(lambda: None)

    def set_commands_for_slot(self, slot: int, on_command: callable, off_command: callable):
        self.on_commands[slot] = on_command
        self.off_commands[slot] = off_command


    def on_button_was_pushed(self, slot: int):
        self.on_commands[slot].execute()
        self.undo_command = self.on_commands[slot]

    def off_command_was_pushed(self, slot: int):
        self.off_commands[slot].execute()
        self.undo_command = self.off_commands[slot]

    def undo_button_was_pushed(self):
        self.undo_command.undo()

light = Light()

ceiling_fan = CeilingFan(location="Kitchen")

remote_control = RemoteControl()


remote_control.set_commands_for_slot(0, light.on, light.off)

remote_control.set_commands_for_slot(1, ceiling_fan.high, ceiling_fan.off)

remote_control.on_button_was_pushed(1)

remote_control.on_button_was_pushed(0)