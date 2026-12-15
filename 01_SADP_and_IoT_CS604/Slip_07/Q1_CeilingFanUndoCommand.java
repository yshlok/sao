interface Command {
    void execute();
    void undo();
}

// Receiver
class CeilingFan {
    public static final int HIGH = 3;
    public static final int MEDIUM = 2;
    public static final int LOW = 1;
    public static final int OFF = 0;

    private String location;
    private int speed;

    public CeilingFan(String location) {
        this.location = location;
        this.speed = OFF;
    }

    public void high()   { speed = HIGH;   System.out.println(location + " ceiling fan is on HIGH"); }
    public void medium() { speed = MEDIUM; System.out.println(location + " ceiling fan is on MEDIUM"); }
    public void low()    { speed = LOW;    System.out.println(location + " ceiling fan is on LOW"); }
    public void off()    { speed = OFF;    System.out.println(location + " ceiling fan is OFF"); }
    public int getSpeed() { return speed; }
}

// Base helper for fan speed commands so undo logic isn't duplicated
abstract class CeilingFanCommand implements Command {
    protected CeilingFan ceilingFan;
    protected int prevSpeed;

    public CeilingFanCommand(CeilingFan ceilingFan) {
        this.ceilingFan = ceilingFan;
    }

    @Override
    public void undo() {
        if (prevSpeed == CeilingFan.HIGH) ceilingFan.high();
        else if (prevSpeed == CeilingFan.MEDIUM) ceilingFan.medium();
        else if (prevSpeed == CeilingFan.LOW) ceilingFan.low();
        else ceilingFan.off();
    }
}

class CeilingFanHighCommand extends CeilingFanCommand {
    public CeilingFanHighCommand(CeilingFan fan) { super(fan); }
    @Override
    public void execute() {
        prevSpeed = ceilingFan.getSpeed();
        ceilingFan.high();
    }
}

class CeilingFanMediumCommand extends CeilingFanCommand {
    public CeilingFanMediumCommand(CeilingFan fan) { super(fan); }
    @Override
    public void execute() {
        prevSpeed = ceilingFan.getSpeed();
        ceilingFan.medium();
    }
}

class CeilingFanOffCommand extends CeilingFanCommand {
    public CeilingFanOffCommand(CeilingFan fan) { super(fan); }
    @Override
    public void execute() {
        prevSpeed = ceilingFan.getSpeed();
        ceilingFan.off();
    }
}

// Invoker with Undo support
class RemoteControlWithUndo {
    private Command lastCommand;

    public void pressButton(Command cmd) {
        cmd.execute();
        lastCommand = cmd;
    }

    public void pressUndo() {
        if (lastCommand != null) {
            System.out.print("[UNDO] ");
            lastCommand.undo();
        }
    }
}

public class Q1_CeilingFanUndoCommand {
    public static void main(String[] args) {
        RemoteControlWithUndo remote = new RemoteControlWithUndo();
        CeilingFan fan = new CeilingFan("Living Room");

        Command fanMedium = new CeilingFanMediumCommand(fan);
        Command fanHigh = new CeilingFanHighCommand(fan);
        Command fanOff = new CeilingFanOffCommand(fan);

        remote.pressButton(fanMedium);
        remote.pressButton(fanOff);
        remote.pressUndo(); // Restores MEDIUM

        remote.pressButton(fanHigh);
        remote.pressUndo(); // Restores MEDIUM
    }
}
