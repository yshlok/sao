import java.util.*;

// Subject
class NumberSubject {
    private List<NumberObserver> observers = new ArrayList<>();
    private int state;

    public void attach(NumberObserver observer) {
        observers.add(observer);
    }

    public int getState() {
        return state;
    }

    public void setState(int state) {
        this.state = state;
        notifyAllObservers();
    }

    private void notifyAllObservers() {
        for (NumberObserver observer : observers) {
            observer.update();
        }
    }
}

// Abstract Observer
abstract class NumberObserver {
    protected NumberSubject subject;
    public abstract void update();
}

// Concrete Observers
class BinaryObserver extends NumberObserver {
    public BinaryObserver(NumberSubject subject) {
        this.subject = subject;
        this.subject.attach(this);
    }
    @Override
    public void update() {
        System.out.println("Binary String      : " + Integer.toBinaryString(subject.getState()));
    }
}

class OctalObserver extends NumberObserver {
    public OctalObserver(NumberSubject subject) {
        this.subject = subject;
        this.subject.attach(this);
    }
    @Override
    public void update() {
        System.out.println("Octal String       : " + Integer.toOctalString(subject.getState()));
    }
}

class HexaObserver extends NumberObserver {
    public HexaObserver(NumberSubject subject) {
        this.subject = subject;
        this.subject.attach(this);
    }
    @Override
    public void update() {
        System.out.println("Hexadecimal String : " + Integer.toHexString(subject.getState()).toUpperCase());
    }
}

public class Q1_NumberConversionObserver {
    public static void main(String[] args) {
        NumberSubject subject = new NumberSubject();

        new HexaObserver(subject);
        new OctalObserver(subject);
        new BinaryObserver(subject);

        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a decimal number: ");
        int num1 = sc.nextInt();
        System.out.println("Converting Decimal " + num1 + ":");
        subject.setState(num1);

        System.out.print("\nChange the decimal number to: ");
        int num2 = sc.nextInt();
        System.out.println("Converting Decimal " + num2 + ":");
        subject.setState(num2);

        sc.close();
    }
}
