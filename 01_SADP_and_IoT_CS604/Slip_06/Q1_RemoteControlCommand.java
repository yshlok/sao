// Command interface
interface Command {
    void execute();
}

// Receiver
class Light {
    String location;
    public Light(String location) { this.location = location; }
    public void on()  { System.out.println(location + " Light is ON"); }
    public void off() { System.out.println(location + " Light is OFF"); }
}

// Concrete Commands
class LightOnCommand implements Command {
    Light light;
    public LightOnCommand(Light light) { this.light = light; }
    @Override
    public void execute() { light.on(); }
}

class LightOffCommand implements Command {
    Light light;
    public LightOffCommand(Light light) { this.light = light; }
    @Override
    public void execute() { light.off(); }
}

// Invoker
class SimpleRemoteControl {
    Command slot;
    public void setCommand(Command command) { this.slot = command; }
    public void buttonWasPressed() { slot.execute(); }
}

public class Q1_RemoteControlCommand {
    public static void main(String[] args) {
        SimpleRemoteControl remote = new SimpleRemoteControl();
        Light livingRoomLight = new Light("Living Room");

        remote.setCommand(new LightOnCommand(livingRoomLight));
        remote.buttonWasPressed();

        remote.setCommand(new LightOffCommand(livingRoomLight));
        remote.buttonWasPressed();
    }
}
