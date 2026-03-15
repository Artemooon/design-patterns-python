from abc import abstractmethod, ABC


class Command(ABC):

    @abstractmethod
    def execute(self):
        raise NotImplementedError


    @abstractmethod
    def undo(self):
        raise NotImplementedError

class NoCommand(Command):

    def execute(self):
        print("No command set!")

    def undo(self):
        print("No undo")

class RemoteControl:
    def __init__(self):
        slots_count = 7
        no_command = NoCommand()
        self.on_commands: list[Command] = []
        self.off_commands: list[Command] = []
        self.undo_command: Command

        for _ in range(slots_count):
            self.on_commands.append(no_command)
            self.off_commands.append(no_command)
        self.undo_command = no_command

    def set_commands_for_slot(self, slot: int, on_command: Command, off_command: Command):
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

    def __str__(self):
        final_str = ""
        for command_i in range((len(self.on_commands))):
            command_str = f"slot[{command_i}] on command: {self.on_commands[command_i].__class__.__name__}, off command {self.off_commands[command_i].__class__.__name__}"
            final_str += f"\n {command_str}"

        return final_str

class Light:
    def on(self):
        print("Light is on")

    def off(self):
        print("Light is off")

class LightOnCommand(Command):

    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.on()

    def undo(self):
        self.light.off()

class LightOffCommand(Command):

    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.off()

    def undo(self):
        self.light.on()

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

class TvOnCommand(Command):

    def __init__(self, tv: Tv):
        self.tv = tv

    def execute(self):
        self.tv.on()
        self.tv.setInputChannel(1)
        self.tv.setVolume(10)

    def undo(self):
        self.tv.off()

class TvOffCommand(Command):

    def __init__(self, tv: Tv):
        self.tv = tv

    def execute(self):
        self.tv.off()

    def undo(self):
        self.tv.on()
        self.tv.setInputChannel(1)
        self.tv.setVolume(10)

class StereoOnWithCdCommand(Command):

    def __init__(self, stereo: Stereo):
        self.stereo = stereo


    def execute(self):
        self.stereo.on()
        self.stereo.setCd()
        self.stereo.setVolume(20)

    def undo(self):
        self.stereo.off()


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

class CeilingFanHighCommand(Command):

    def __init__(self, ceiling_fan: CeilingFan):
        self.ceiling_fan = ceiling_fan
        self.prev_speed = None

    def execute(self):
        self.prev_speed = self.ceiling_fan.get_speed()
        self.ceiling_fan.high()

    def undo(self):
        if self.prev_speed == self.ceiling_fan.HIGH:
            self.ceiling_fan.high()
        elif self.prev_speed == self.ceiling_fan.MEDIUM:
            self.ceiling_fan.medium()
        elif self.prev_speed == self.ceiling_fan.LOW:
            self.ceiling_fan.low()
        elif self.prev_speed == self.ceiling_fan.OFF:
            self.ceiling_fan.off()



class CeilingFanMediumCommand(Command):
    def __init__(self, ceiling_fan: CeilingFan):
        self.ceiling_fan = ceiling_fan
        self.prev_speed = None

    def execute(self):
        self.prev_speed = self.ceiling_fan.get_speed()
        self.ceiling_fan.medium()

    def undo(self):
        if self.prev_speed == self.ceiling_fan.HIGH:
            self.ceiling_fan.high()
        elif self.prev_speed == self.ceiling_fan.MEDIUM:
            self.ceiling_fan.medium()
        elif self.prev_speed == self.ceiling_fan.LOW:
            self.ceiling_fan.low()
        elif self.prev_speed == self.ceiling_fan.OFF:
            self.ceiling_fan.off()


class CeilingFanLowCommand(Command):
    def __init__(self, ceiling_fan: CeilingFan):
        self.ceiling_fan = ceiling_fan
        self.prev_speed = None

    def execute(self):
        self.prev_speed = self.ceiling_fan.get_speed()
        self.ceiling_fan.low()

    def undo(self):
        if self.prev_speed == self.ceiling_fan.HIGH:
            self.ceiling_fan.high()
        elif self.prev_speed == self.ceiling_fan.MEDIUM:
            self.ceiling_fan.medium()
        elif self.prev_speed == self.ceiling_fan.LOW:
            self.ceiling_fan.low()
        elif self.prev_speed == self.ceiling_fan.OFF:
            self.ceiling_fan.off()


class CeilingFanOffCommand(Command):
    def __init__(self, ceiling_fan: CeilingFan):
        self.ceiling_fan = ceiling_fan
        self.prev_speed = None

    def execute(self):
        self.prev_speed = self.ceiling_fan.get_speed()
        self.ceiling_fan.off()

    def undo(self):
        if self.prev_speed == self.ceiling_fan.HIGH:
            self.ceiling_fan.high()
        elif self.prev_speed == self.ceiling_fan.MEDIUM:
            self.ceiling_fan.medium()
        elif self.prev_speed == self.ceiling_fan.LOW:
            self.ceiling_fan.low()
        elif self.prev_speed == self.ceiling_fan.OFF:
            self.ceiling_fan.off()

class MacroCommand(Command):

    def __init__(self, commands: list[Command]):
        self.commands = commands

    def execute(self):
        for command in self.commands:
            command.execute()

    def undo(self):
        for command in reversed(self.commands):
            command.undo()

remote_control = RemoteControl()

light = Light()
tv = Tv("Living room")

light_on_command = LightOnCommand(light)
light_of_command = LightOffCommand(light)

tv_on_command = TvOnCommand(tv)
tv_off_command = TvOffCommand(tv)

remote_control.set_commands_for_slot(1, light_on_command, light_of_command)
remote_control.set_commands_for_slot(2, tv_on_command, tv_off_command)

remote_control.on_button_was_pushed(1)
remote_control.undo_button_was_pushed()

remote_control.on_button_was_pushed(2)

remote_control.undo_button_was_pushed()

remote_control.off_command_was_pushed(1)

print(str(remote_control))


ceiling_fan = CeilingFan("Kitchen")

ceiling_fan_high_command = CeilingFanHighCommand(ceiling_fan)
ceiling_fan_medium_command = CeilingFanMediumCommand(ceiling_fan)

ceiling_fan_off_command = CeilingFanOffCommand(ceiling_fan)

remote_control.set_commands_for_slot(5, ceiling_fan_high_command, ceiling_fan_off_command)
remote_control.set_commands_for_slot(6, ceiling_fan_medium_command, ceiling_fan_off_command)

remote_control.on_button_was_pushed(5)
remote_control.on_button_was_pushed(6)

remote_control.undo_button_was_pushed()

party_on: list[Command] = [light_of_command, tv_on_command, ceiling_fan_high_command]
party_off: list[Command] = [light_on_command, tv_off_command, ceiling_fan_off_command]

party_on_macro = MacroCommand(party_on)

party_off_macro = MacroCommand(party_off)

remote_control.set_commands_for_slot(3, party_on_macro, party_off_macro)

remote_control.on_button_was_pushed(3)

remote_control.off_command_was_pushed(3)

remote_control.undo_button_was_pushed()