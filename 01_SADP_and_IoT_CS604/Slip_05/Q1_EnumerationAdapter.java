import java.util.*;

// Adapter that adapts legacy Enumeration to modern Iterator interface
class EnumerationIterator implements Iterator<Object> {
    private Enumeration<?> enumeration;

    public EnumerationIterator(Enumeration<?> enumeration) {
        this.enumeration = enumeration;
    }

    @Override
    public boolean hasNext() {
        return enumeration.hasMoreElements();
    }

    @Override
    public Object next() {
        return enumeration.nextElement();
    }

    @Override
    public void remove() {
        throw new UnsupportedOperationException("Remove is not supported by Enumeration");
    }
}

public class Q1_EnumerationAdapter {
    public static void main(String[] args) {
        Vector<String> items = new Vector<>(Arrays.asList("Java", "Python", "IoT", "DevOps"));

        // Vector provides legacy Enumeration
        Enumeration<String> enumeration = items.elements();

        // Adapt Enumeration into Iterator
        Iterator<Object> iterator = new EnumerationIterator(enumeration);

        System.out.println("Iterating Vector using EnumerationIterator Adapter:");
        while (iterator.hasNext()) {
            System.out.println(" -> " + iterator.next());
        }
    }
}
