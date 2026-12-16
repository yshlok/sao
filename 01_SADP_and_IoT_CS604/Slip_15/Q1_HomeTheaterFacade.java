class Amplifier {
    public void on() { System.out.println("Amplifier ON"); }
    public void off() { System.out.println("Amplifier OFF"); }
    public void setDvd() { System.out.println("Amplifier setting DVD"); }
    public void setSurroundSound() { System.out.println("Amplifier surround sound ON"); }
    public void setVolume(int level) { System.out.println("Amplifier volume set to " + level); }
}

class DvdPlayer {
    public void on() { System.out.println("DVD Player ON"); }
    public void play(String movie) { System.out.println("Playing movie: " + movie); }
    public void stop() { System.out.println("DVD Player stopped"); }
    public void eject() { System.out.println("DVD Player ejected disc"); }
    public void off() { System.out.println("DVD Player OFF"); }
}

class Projector {
    public void on() { System.out.println("Projector ON"); }
    public void wideScreenMode() { System.out.println("Projector in widescreen mode"); }
    public void off() { System.out.println("Projector OFF"); }
}

class TheaterLights {
    public void dim(int level) { System.out.println("Theater Lights dimming to " + level + "%"); }
    public void on() { System.out.println("Theater Lights ON"); }
}

class Screen {
    public void down() { System.out.println("Theater Screen going down"); }
    public void up() { System.out.println("Theater Screen going up"); }
}

class PopcornPopper {
    public void on() { System.out.println("Popcorn Popper ON"); }
    public void pop() { System.out.println("Popcorn Popper popping popcorn!"); }
    public void off() { System.out.println("Popcorn Popper OFF"); }
}

class HomeTheaterFacade {
    private Amplifier amp;
    private DvdPlayer dvd;
    private Projector projector;
    private TheaterLights lights;
    private Screen screen;
    private PopcornPopper popper;

    public HomeTheaterFacade(Amplifier amp, DvdPlayer dvd, Projector projector,
                             TheaterLights lights, Screen screen, PopcornPopper popper) {
        this.amp = amp;
        this.dvd = dvd;
        this.projector = projector;
        this.lights = lights;
        this.screen = screen;
        this.popper = popper;
    }

    public void watchMovie(String movie) {
        popper.on();
        popper.pop();
        lights.dim(10);
        screen.down();
        projector.on();
        projector.wideScreenMode();
        amp.on();
        amp.setDvd();
        amp.setSurroundSound();
        amp.setVolume(5);
        dvd.on();
        dvd.play(movie);
    }

    public void endMovie() {
        popper.off();
        lights.on();
        screen.up();
        projector.off();
        amp.off();
        dvd.stop();
        dvd.eject();
        dvd.off();
    }
}

public class Q1_HomeTheaterFacade {
    public static void main(String[] args) {
        HomeTheaterFacade homeTheater = new HomeTheaterFacade(
                new Amplifier(), new DvdPlayer(), new Projector(),
                new TheaterLights(), new Screen(), new PopcornPopper()
        );

        homeTheater.watchMovie("Inception");
        homeTheater.endMovie();
    }
}
