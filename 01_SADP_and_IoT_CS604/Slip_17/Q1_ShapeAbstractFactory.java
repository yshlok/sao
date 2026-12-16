interface Shape {
    void draw();
}

class Rectangle implements Shape {
    public void draw() { System.out.println("Inside Rectangle::draw() method."); }
}

class Square implements Shape {
    public void draw() { System.out.println("Inside Square::draw() method."); }
}

class RoundedRectangle implements Shape {
    public void draw() { System.out.println("Inside RoundedRectangle::draw() method."); }
}

class RoundedSquare implements Shape {
    public void draw() { System.out.println("Inside RoundedSquare::draw() method."); }
}

abstract class AbstractFactory {
    abstract Shape getShape(String shapeType);
}

class ShapeFactory extends AbstractFactory {
    @Override
    Shape getShape(String shapeType) {
        if (shapeType.equalsIgnoreCase("RECTANGLE")) return new Rectangle();
        if (shapeType.equalsIgnoreCase("SQUARE"))    return new Square();
        return null;
    }
}

class RoundedShapeFactory extends AbstractFactory {
    @Override
    Shape getShape(String shapeType) {
        if (shapeType.equalsIgnoreCase("RECTANGLE")) return new RoundedRectangle();
        if (shapeType.equalsIgnoreCase("SQUARE"))    return new RoundedSquare();
        return null;
    }
}

class FactoryProducer {
    public static AbstractFactory getFactory(boolean rounded) {
        return rounded ? new RoundedShapeFactory() : new ShapeFactory();
    }
}

public class Q1_ShapeAbstractFactory {
    public static void main(String[] args) {

        AbstractFactory shapeFactory = FactoryProducer.getFactory(false);
        Shape s1 = shapeFactory.getShape("RECTANGLE");
        s1.draw();
        Shape s2 = shapeFactory.getShape("SQUARE");
        s2.draw();

        AbstractFactory roundedFactory = FactoryProducer.getFactory(true);
        Shape s3 = roundedFactory.getShape("RECTANGLE");
        s3.draw();
        Shape s4 = roundedFactory.getShape("SQUARE");
        s4.draw();
    }
}
