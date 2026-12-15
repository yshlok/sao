abstract class Pizza {
    String name;
    public void prepare() { System.out.println("Preparing " + name); }
    public void Bake()    { System.out.println("Baking " + name + " for 25 minutes at 350"); }
    public void cut()     { System.out.println("Cutting " + name + " into diagonal slices"); }
    public void box()     { System.out.println("Placing " + name + " in official PizzaStore box"); }
    public String getName() { return name; }
}

class NyStyleCheesePizza extends Pizza {
    public NyStyleCheesePizza() { name = "NY Style Sauce and Cheese Pizza"; }
}

class ChicagoStyleCheesePizza extends Pizza {
    public ChicagoStyleCheesePizza() { name = "Chicago Style Deep Dish Cheese Pizza"; }
    @Override
    public void cut() { System.out.println("Cutting " + name + " into square slices"); }
}

abstract class PizzaStore {
    public Pizza orederPizza(String type) {
        Pizza pizza = createPizza(type);
        if (pizza == null) return null;
        pizza.prepare();
        pizza.Bake();
        pizza.cut();
        pizza.box();
        return pizza;
    }
    protected abstract Pizza createPizza(String type);
}

class NYPizzaStore extends PizzaStore {
    @Override
    protected Pizza createPizza(String type) {
        if (type.equalsIgnoreCase("cheese")) return new NyStyleCheesePizza();
        return null;
    }
}

class ChicagoPizzaStore extends PizzaStore {
    @Override
    protected Pizza createPizza(String type) {
        if (type.equalsIgnoreCase("cheese")) return new ChicagoStyleCheesePizza();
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
