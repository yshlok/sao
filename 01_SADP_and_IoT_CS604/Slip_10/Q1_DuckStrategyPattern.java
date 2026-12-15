// Strategy Interfaces
interface FlyBehavior {
    void fly();
}

interface QuackBehavior {
    void quack();
}

// Concrete Fly Behaviors
class FlyWithWings implements FlyBehavior {
    public void fly() { System.out.println("I'm flying with wings!"); }
}

class FlyNoWay implements FlyBehavior {
    public void fly() { System.out.println("I can't fly."); }
}

class FlyRocketPowered implements FlyBehavior {
    public void fly() { System.out.println("I'm flying with a rocket!"); }
}

// Concrete Quack Behaviors
class Quack implements QuackBehavior {
    public void quack() { System.out.println("Quack! Quack!"); }
}

class Squeak implements QuackBehavior {
    public void quack() { System.out.println("Squeak!"); }
}

class MuteQuack implements QuackBehavior {
    public void quack() { System.out.println("<< Silence >>"); }
}

// Context class holding current behaviors
abstract class Duck {
    protected FlyBehavior flyBehavior;
    protected QuackBehavior quackBehavior;

    public void performFly()   { flyBehavior.fly(); }
    public void performQuack() { quackBehavior.quack(); }
    public void swim()         { System.out.println("All ducks float!"); }
    public abstract void display();

    // Change behavior dynamically at runtime
    public void setFlyBehavior(FlyBehavior fb)     { this.flyBehavior = fb; }
    public void setQuackBehavior(QuackBehavior qb) { this.quackBehavior = qb; }
}

class MallardDuck extends Duck {
    public MallardDuck() {
        flyBehavior = new FlyWithWings();
        quackBehavior = new Quack();
    }
    public void display() { System.out.println("I'm a real Mallard duck"); }
}

class ModelDuck extends Duck {
    public ModelDuck() {
        flyBehavior = new FlyNoWay();
        quackBehavior = new MuteQuack();
    }
    public void display() { System.out.println("I'm a model duck"); }
}

public class Q1_DuckStrategyPattern {
    public static void main(String[] args) {
        Duck mallard = new MallardDuck();
        mallard.display();
        mallard.performQuack();
        mallard.performFly();

        System.out.println();

        Duck model = new ModelDuck();
        model.display();
        model.performFly();
        // Dynamically switch flying behavior
        model.setFlyBehavior(new FlyRocketPowered());
        model.performFly();
    }
}
