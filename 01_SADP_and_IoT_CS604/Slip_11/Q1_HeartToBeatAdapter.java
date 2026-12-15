// Target Interface expected by Client/Controller
interface BeatModelInterface {
    void initialize();
    void on();
    void off();
    void setBPM(int bpm);
    int getBPM();
}

// Adaptee Interface (Heart Model)
interface HeartModelInterface {
    int getHeartRate();
    void registerBeatObserver();
}

// Concrete Adaptee
class HeartModel implements HeartModelInterface {
    private int heartRate = 72;

    @Override
    public int getHeartRate() {
        return heartRate;
    }

    @Override
    public void registerBeatObserver() {
        System.out.println("Heart beat observer registered.");
    }
}

// Adapter: Adapts HeartModelInterface to BeatModelInterface
class HeartAdapter implements BeatModelInterface {
    private HeartModelInterface heart;

    public HeartAdapter(HeartModelInterface heart) {
        this.heart = heart;
    }

    @Override public void initialize() { System.out.println("HeartAdapter initialized."); }
    @Override public void on()         { System.out.println("Heart monitoring ON."); }
    @Override public void off()        { System.out.println("Heart monitoring OFF."); }
    @Override public void setBPM(int bpm) {
        System.out.println("Cannot set BPM directly on a HeartModel!");
    }

    @Override
    public int getBPM() {
        return heart.getHeartRate();
    }
}

public class Q1_HeartToBeatAdapter {
    public static void main(String[] args) {
        HeartModelInterface heart = new HeartModel();
        BeatModelInterface beatModel = new HeartAdapter(heart);

        beatModel.initialize();
        beatModel.on();
        System.out.println("Current Heart Rate (as BPM): " + beatModel.getBPM());
        beatModel.setBPM(90); // Demonstrates adapting unsupported operation
        beatModel.off();
    }
}
