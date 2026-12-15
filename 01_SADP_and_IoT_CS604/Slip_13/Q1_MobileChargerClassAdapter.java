// Volt class to measure volts
class Volt {
    private int volts;

    public Volt(int volts) { this.volts = volts; }
    public int getVolts() { return volts; }
    public void setVolts(int volts) { this.volts = volts; }
}

// Adaptee class producing constant 120V
class Socket {
    public Volt getVolt() {
        return new Volt(120);
    }
}

// Target Interface
interface SocketAdapter {
    Volt get120Volt();
    Volt get12Volt();
    Volt get3Volt();
}

// Class Adapter: extends Socket (Adaptee) and implements SocketAdapter (Target)
class SocketClassAdapterImpl extends Socket implements SocketAdapter {
    @Override
    public Volt get120Volt() {
        return getVolt();
    }

    @Override
    public Volt get12Volt() {
        Volt v = getVolt();
        return convertVolt(v, 10);
    }

    @Override
    public Volt get3Volt() {
        Volt v = getVolt();
        return convertVolt(v, 40);
    }

    private Volt convertVolt(Volt v, int divisor) {
        return new Volt(v.getVolts() / divisor);
    }
}

public class Q1_MobileChargerClassAdapter {
    public static void main(String[] args) {
        SocketAdapter adapter = new SocketClassAdapterImpl();

        Volt v3 = adapter.get3Volt();
        Volt v12 = adapter.get12Volt();
        Volt v120 = adapter.get120Volt();

        System.out.println("3V   using Class Adapter = " + v3.getVolts() + "V");
        System.out.println("12V  using Class Adapter = " + v12.getVolts() + "V");
        System.out.println("120V using Class Adapter = " + v120.getVolts() + "V");
    }
}
