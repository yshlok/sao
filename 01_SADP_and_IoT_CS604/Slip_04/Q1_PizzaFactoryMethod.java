// Abstract Product
abstract class Pizza {
    String name;

    public void prepare() { System.out.println("Preparing " + name); }
    public void Bake()    { System.out.println("Baking " + name + " for 25 minutes at 350"); }
    public void cut()     { System.out.println("Cutting " + name + " into diagonal slices"); }
    public void box()     { System.out.println("Placing " + name + " in official PizzaStore box"); }
    public String getName() { return name; }
}

// Concrete Products
class NyStyleCheesePizza extends Pizza {
    public NyStyleCheesePizza() {
        name = "NY Style Sauce and Cheese Pizza";
    }
}

class NyStyleVeggiePizza extends Pizza {
    public NyStyleVeggiePizza() {
        name = "NY Style Veggie Pizza";
    }
}

class ChicagoStyleCheesePizza extends Pizza {
    public ChicagoStyleCheesePizza() {
        name = "Chicago Style Deep Dish Cheese Pizza";
    }

    @Override
    public void cut() {
        System.out.println("Cutting " + name + " into square slices");
    }
}

class ChicagoStyleVeggiePizza extends Pizza {
    public ChicagoStyleVeggiePizza() {
        name = "Chicago Style Veggie Pizza";
    }
}

// Creator (Factory Method)
abstract class PizzaStore {
    public Pizza orederPizza(String type) {
        Pizza pizza = createPizza(type);
        if (pizza == null) {
            System.out.println("Unknown pizza type: " + type);
            return null;
        }
        pizza.prepare();
        pizza.Bake();
        pizza.cut();
        pizza.box();
        return pizza;
    }

    // Factory Method implemented by subclasses
    protected abstract Pizza createPizza(String type);
}

class NYPizzaStore extends PizzaStore {
    @Override
    protected Pizza createPizza(String type) {
        if (type.equalsIgnoreCase("cheese")) return new NyStyleCheesePizza();
        if (type.equalsIgnoreCase("veggie")) return new NyStyleVeggiePizza();
        return null;
    }
}

class ChicagoPizzaStore extends PizzaStore {
    @Override
    protected Pizza createPizza(String type) {
        if (type.equalsIgnoreCase("cheese")) return new ChicagoStyleCheesePizza();
        if (type.equalsIgnoreCase("veggie")) return new ChicagoStyleVeggiePizza();
        return null;
    }
}

public class Q1_PizzaFactoryMethod {
    public static void main(String[] args) {
        PizzaStore nyStore = new NYPizzaStore();
        PizzaStore chicagoStore = new ChicagoPizzaStore();

        Pizza p1 = nyStore.orederPizza("cheese");
        System.out.println("Ordered a " + p1.getName() + "\n");

        Pizza p2 = chicagoStore.orederPizza("cheese");
        System.out.println("Ordered a " + p2.getName());
    }
}
