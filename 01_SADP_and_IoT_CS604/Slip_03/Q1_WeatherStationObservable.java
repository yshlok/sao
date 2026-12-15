import java.util.Observable;
import java.util.Observer;

// Subject / Observable class
@SuppressWarnings("deprecation")
class WeatherData extends Observable {
    private float temperature;
    private float humidity;
    private float pressure;

    public WeatherData() {}

    public void mesurmentsChanged() {
        setChanged();
        notifyObservers(); // Pull model: observers call getters
    }

    public void setMesurment(float temperature, float humidity, float pressure) {
        this.temperature = temperature;
        this.humidity = humidity;
        this.pressure = pressure;
        mesurmentsChanged();
    }

    public float getTemperature() { return temperature; }
    public float getHumidity()    { return humidity; }
    public float getPressure()    { return pressure; }
}

// Observer Display
@SuppressWarnings("deprecation")
class CurrentConditionsDisplay implements Observer {
    private float temperature;
    private float humidity;
    private float pressure;

    public CurrentConditionsDisplay(Observable observable) {
        observable.addObserver(this);
    }

    @Override
    public void update(Observable obs, Object arg) {
        if (obs instanceof WeatherData) {
            WeatherData wd = (WeatherData) obs;
            this.temperature = wd.getTemperature();
            this.humidity = wd.getHumidity();
            this.pressure = wd.getPressure();
            display();
        }
    }

    public void display() {
        System.out.println("Current Weather -> Temp: " + temperature
                + " C, Humidity: " + humidity
                + " %, Pressure: " + pressure + " hPa");
    }
}

public class Q1_WeatherStationObservable {
    public static void main(String[] args) {
        WeatherData weatherData = new WeatherData();
        new CurrentConditionsDisplay(weatherData);

        weatherData.setMesurment(30.5f, 65.0f, 1013.2f);
        weatherData.setMesurment(28.0f, 70.0f, 1010.5f);
        weatherData.setMesurment(32.2f, 55.0f, 1015.0f);
    }
}
