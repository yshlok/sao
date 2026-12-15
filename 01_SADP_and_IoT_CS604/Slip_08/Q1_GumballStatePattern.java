interface State {
    void insertQuarter();
    void ejectQuarter();
    void turnCrank();
    void dispense();
}

class NoQuarterState implements State {
    GumballMachine machine;
    public NoQuarterState(GumballMachine machine) { this.machine = machine; }

    public void insertQuarter() {
        System.out.println("You inserted a quarter");
        machine.setState(machine.getHasQuarterState());
    }
    public void ejectQuarter() { System.out.println("You haven't inserted a quarter"); }
    public void turnCrank()    { System.out.println("You turned, but there's no quarter"); }
    public void dispense()     { System.out.println("You need to pay first"); }
}

class HasQuarterState implements State {
    GumballMachine machine;
    public HasQuarterState(GumballMachine machine) { this.machine = machine; }

    public void insertQuarter() { System.out.println("You can't insert another quarter"); }
    public void ejectQuarter() {
        System.out.println("Quarter returned");
        machine.setState(machine.getNoQuarterState());
    }
    public void turnCrank() {
        System.out.println("You turned...");
        machine.setState(machine.getSoldState());
    }
    public void dispense() { System.out.println("No gumball dispensed"); }
}

class SoldState implements State {
    GumballMachine machine;
    public SoldState(GumballMachine machine) { this.machine = machine; }

    public void insertQuarter() { System.out.println("Please wait, already giving a gumball"); }
    public void ejectQuarter()  { System.out.println("Sorry, you already turned the crank"); }
    public void turnCrank()     { System.out.println("Turning twice doesn't get another gumball!"); }
    public void dispense() {
        machine.releaseBall();
        if (machine.getCount() > 0) {
            machine.setState(machine.getNoQuarterState());
        } else {
            System.out.println("Oops, out of gumballs!");
            machine.setState(machine.getSoldOutState());
        }
    }
}

class SoldOutState implements State {
    GumballMachine machine;
    public SoldOutState(GumballMachine machine) { this.machine = machine; }

    public void insertQuarter() { System.out.println("Machine is sold out"); }
    public void ejectQuarter()  { System.out.println("You can't eject, haven't inserted a quarter"); }
    public void turnCrank()     { System.out.println("You turned, but there are no gumballs"); }
    public void dispense()      { System.out.println("No gumball dispensed"); }
}

class GumballMachine {
    private State soldOutState;
    private State noQuarterState;
    private State hasQuarterState;
    private State soldState;

    private State state; // Instance variable holding current state
    private int count;

    public GumballMachine(int numberGumballs) {
        soldOutState = new SoldOutState(this);
        noQuarterState = new NoQuarterState(this);
        hasQuarterState = new HasQuarterState(this);
        soldState = new SoldState(this);

        this.count = numberGumballs;
        this.state = (numberGumballs > 0) ? noQuarterState : soldOutState;
    }

    public void insertQuarter() { state.insertQuarter(); }
    public void ejectQuarter()  { state.ejectQuarter(); }
    public void turnCrank() {
        state.turnCrank();
        state.dispense();
    }

    public void releaseBall() {
        System.out.println("A gumball comes rolling out the slot...");
        if (count > 0) count--;
    }

    public void setState(State state) { this.state = state; }
    public int getCount()             { return count; }
    public State getSoldOutState()    { return soldOutState; }
    public State getNoQuarterState()  { return noQuarterState; }
    public State getHasQuarterState() { return hasQuarterState; }
    public State getSoldState()       { return soldState; }

    @Override
    public String toString() {
        return "GumballMachine [Inventory=" + count + ", State=" + state.getClass().getSimpleName() + "]";
    }
}

public class Q1_GumballStatePattern {
    public static void main(String[] args) {
        GumballMachine gm = new GumballMachine(2);
        System.out.println(gm);

        gm.insertQuarter();
        gm.turnCrank();
        System.out.println(gm);

        gm.insertQuarter();
        gm.ejectQuarter();
        gm.turnCrank(); // No quarter

        gm.insertQuarter();
        gm.turnCrank();
        System.out.println(gm);

        gm.insertQuarter(); // Sold out
    }
}
