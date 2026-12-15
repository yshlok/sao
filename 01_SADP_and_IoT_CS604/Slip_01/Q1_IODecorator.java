import java.io.*;

// Decorator class that extends FilterInputStream to convert uppercase to lowercase
class LowerCaseInputStream extends FilterInputStream {
    public LowerCaseInputStream(InputStream in) {
        super(in);
    }

    @Override
    public int read() throws IOException {
        int c = super.read();
        return (c == -1 ? c : Character.toLowerCase((char) c));
    }

    @Override
    public int read(byte[] b, int offset, int len) throws IOException {
        int result = super.read(b, offset, len);
        for (int i = offset; i < offset + result; i++) {
            b[i] = (byte) Character.toLowerCase((char) b[i]);
        }
        return result;
    }
}

public class Q1_IODecorator {
    public static void main(String[] args) {
        String sampleText = "HELLO WORLD! JAVA I/O DECORATOR PATTERN TEST.";
        System.out.println("Original Text : " + sampleText);
        System.out.print("Converted Text: ");

        try (InputStream in = new LowerCaseInputStream(
                new BufferedInputStream(new ByteArrayInputStream(sampleText.getBytes())))) {
            int c;
            while ((c = in.read()) >= 0) {
                System.out.print((char) c);
            }
            System.out.println();
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
