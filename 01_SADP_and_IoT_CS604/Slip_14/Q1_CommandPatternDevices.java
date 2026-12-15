// Command Interface
interface Command {
    void execute();
}

// Receivers
class Light {
    public void on()  { System.out.println("Light is ON"); }
    public void off() { System.out.println("Light is OFF"); }
}

class GarageDoor {
    public void up()   { System.out.println("Garage Door is OPEN"); }
    public void down() { System.out.println("Garage Door is CLOSED"); }
}

class Stereo {
    public void on()        { System.out.println("Stereo is ON"); }
    public void setCD()     { System.out.println("Stereo is set for CD input"); }
    public void setVolume(int v) { System.out.println("Stereo volume set to " + v); }
}

// Concrete Commands
class LightOnCommand implements Command {
    Light light;
    public LightOnCommand(Light light) { this.light = light; }
    public void execute() { light.on(); }
}

class LightOffCommand implements Command {
    Light light;
    public LightOffCommand(Light light) { this.light = light; }
    public void execute() { light.off(); }
}

class GarageDoorUpCommand implements Command {
    GarageDoor door;
    public GarageDoorUpCommand(GarageDoor door) { this.door = door; }
    public void execute() { door.up(); }
}

class StereoOnWithCDCommand implements Command {
    Stereo stereo;
    public StereoOnWithCDCommand(Stereo stereo) { this.stereo = stereo; }
    public void execute() {
        stereo.on();
        stereo.setCD();
        stereo.setVolume(11);
    }
}

// Invoker
class RemoteControl {
    public void pressButton(Command command) {
        command.execute();
    }
}

public class Q1_CommandPatternDevices {
    public static void main(String[] args) {
        RemoteControl remote = new RemoteControl();

        Light light = new Light();
        GarageDoor garageDoor = new GarageDoor();
        Stereo stereo = new Stereo();

        remote.pressButton(new LightOnCommand(light));
        remote.pressButton(new LightOffCommand(light));
        remote.pressButton(new GarageDoorUpCommand(garageDoor));
        remote.pressButton(new StereoOnWithCDCommand(stereo));
    }
}
