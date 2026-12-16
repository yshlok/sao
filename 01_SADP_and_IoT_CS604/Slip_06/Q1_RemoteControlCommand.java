interface Command {
    void execute();
}

class Light {
    private String location;
    public Light(String location) { this.location = location; }
    public void on()  { System.out.println(location + " Light is ON"); }
    public void off() { System.out.println(location + " Light is OFF"); }
}

class CeilingFan {
    private String location;
    public CeilingFan(String location) { this.location = location; }
    public void high() { System.out.println(location + " Ceiling Fan is ON"); }
    public void off()  { System.out.println(location + " Ceiling Fan is OFF"); }
}

class LightOnCommand implements Command {
    private Light light;
    public LightOnCommand(Light light) { this.light = light; }
    public void execute() { light.on(); }
}

class LightOffCommand implements Command {
    private Light light;
    public LightOffCommand(Light light) { this.light = light; }
    public void execute() { light.off(); }
}

class CeilingFanOnCommand implements Command {
    private CeilingFan fan;
    public CeilingFanOnCommand(CeilingFan fan) { this.fan = fan; }
    public void execute() { fan.high(); }
}

class CeilingFanOffCommand implements Command {
    private CeilingFan fan;
    public CeilingFanOffCommand(CeilingFan fan) { this.fan = fan; }
    public void execute() { fan.off(); }
}

class NoCommand implements Command {
    public void execute() {}
}

class RemoteControl {
    private Command[] onCommands = new Command[2];
    private Command[] offCommands = new Command[2];

    public RemoteControl() {
        Command noCommand = new NoCommand();
        for (int i = 0; i < 2; i++) {
            onCommands[i] = noCommand;
            offCommands[i] = noCommand;
        }
    }

    public void setCommand(int slot, Command onCommand, Command offCommand) {
        onCommands[slot] = onCommand;
        offCommands[slot] = offCommand;
    }

    public void onButtonWasPushed(int slot)  { onCommands[slot].execute(); }
    public void offButtonWasPushed(int slot) { offCommands[slot].execute(); }
}

public class Q1_RemoteControlCommand {
    public static void main(String[] args) {
        RemoteControl remote = new RemoteControl();
        Light light = new Light("Living Room");
        CeilingFan fan = new CeilingFan("Bedroom");

        remote.setCommand(0, new LightOnCommand(light), new LightOffCommand(light));
        remote.setCommand(1, new CeilingFanOnCommand(fan), new CeilingFanOffCommand(fan));

        remote.onButtonWasPushed(0);
        remote.offButtonWasPushed(0);
        remote.onButtonWasPushed(1);
        remote.offButtonWasPushed(1);
    }
}
