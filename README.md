# CS-604-MJP (SADP + IoT) — 2–4 Hour From-Scratch Exam & Viva Crash Course

**Exam:** Tomorrow (17 Dec 2026) | **Sessions:** 9:00 AM–12:00 PM / 12:00 PM–3:00 PM | **Marks:** 30 (`Q1 = 13`, `Q2 = 13`, `Viva = 4`)

> **Tinkercad Note (College Group):** In `tinkercad.com` -> **Circuits**, search **`PVGCOCS`** -> go under the **People** tab -> open it for practice circuits.

---

## Your 3-Hour Game Plan Tonight
- **Hour 1:** Memorize the **1-line story + 3 keywords** of all **11 Java Design Patterns** (+ Spring).
- **Hour 2:** Understand **how Arduino, Tinkercad, and Raspberry Pi work** + the **7 IoT circuits/programs**.
- **Hour 3:** Drill the **15 Viva Questions** below and learn the **"Point at Your Code" Trick**.

---

# PART 1: HOW TO EXPLAIN ANY JAVA CODE (SADP — Q.1)

Whenever an examiner looks at your Java output and asks *"What did you write?"*, NEVER panic. Just remember which **group** your pattern belongs to:
1. **Creational** (how objects are created): **Singleton, Factory Method, Abstract Factory**
2. **Structural** (how classes/interfaces connect): **Decorator, Adapter, Facade**
3. **Behavioral** (how objects talk & act): **Observer, Command, State, Strategy**

### Memorize This Table (1 Story + 3 Code Words per Pattern)

| Slip | Pattern | Real-Life Analogy | What to Say in Viva (Point at Your Screen!) |
|---|---|---|---|
| **1, 20** | **I/O Decorator** | Wrapping a gift box | "Sir, Decorator adds new behavior without changing the original class. Here `LowerCaseInputStream` extends `FilterInputStream` and overrides `read()` to convert every character using `Character.toLowerCase()`." |
| **12** | **Car Decorator** | Adding toppings/addons | "`BasicCar` implements `Car`. `CarDecorator` wraps a `Car` object, and `SportsCar` / `LuxuryCar` call `super.assemble()` and add their own features dynamically at runtime." |
| **2** | **Singleton (Threads)** | 1 President of a country | "Singleton ensures only **one** object exists in memory. We make the constructor `private`, use `volatile` on `instance`, and use `synchronized` double-checked locking inside `getInstance()` so two threads don't create two objects." |
| **3, 18** | **Observer (Weather)** | YouTube Subscribe | "Observer is a 1-to-many dependency. `WeatherData` extends `java.util.Observable`. When `setMesurment()` updates temp/humidity/pressure, it calls `setChanged()` and `notifyObservers()`, which automatically calls `update()` on `CurrentConditionsDisplay`." |
| **16** | **Observer (Numbers)** | Live score sync | "`Subject` stores the decimal integer `state`. `BinaryObserver`, `OctalObserver`, and `HexaObserver` attach to it. Whenever `setState()` changes the number, `notifyAllObservers()` updates all three formats automatically." |
| **4, 19** | **Factory Method** | Pizza Franchise | "`PizzaStore` defines `orederPizza()` (prepare, Bake, cut, box) and leaves `createPizza()` abstract. Subclasses `NYPizzaStore` and `ChicagoPizzaStore` decide which concrete pizza (`NyStyleCheesePizza`, `ChicagoStyleCheesePizza`) to instantiate." |
| **17** | **Abstract Factory** | Factory of Factories | "Creates families of related objects without naming concrete classes. `FactoryProducer` returns either `ShapeFactory` (Normal shapes) or `RoundedShapeFactory` (Rounded shapes)." |
| **5** | **Adapter (Enum->Iter)** | 3-pin to 2-pin travel plug | "Adapter converts one interface into another the client expects. `EnumerationIterator` implements `Iterator` and wraps a legacy `Enumeration`, mapping `hasNext()` to `hasMoreElements()` and `next()` to `nextElement()`." |
| **11** | **Adapter (Heart->Beat)** | Plug converter | "`HeartAdapter` implements `BeatModelInterface` and wraps `HeartModelInterface`, mapping `getBPM()` to `heart.getHeartRate()`." |
| **13** | **Adapter (Mobile Charger)** | Voltage step-down adapter | "This uses a **Class Adapter** (`extends Socket implements SocketAdapter`). `Socket` gives 120V; the adapter divides it by 10 to give 12V and by 40 to give 3V." |
| **6, 14** | **Command (Remote)** | Waiter's order slip / Remote | "Command turns a request into an object with `execute()`. It decouples the `RemoteControl` (Invoker) from devices like `Light`, `GarageDoor`, `Stereo` (Receivers)." |
| **7** | **Command (Undo Fan)** | Ctrl+Z on remote | "Before changing fan speed in `execute()`, we save `prevSpeed = ceilingFan.getSpeed()`. Calling `undo()` restores the fan back to `prevSpeed`." |
| **8** | **State (Gumball)** | Vending machine states | "`GumballMachine` holds a `state` variable (`NoQuarterState`, `HasQuarterState`, `SoldState`, `SoldOutState`). Every action (`insertQuarter`, `turnCrank`) delegates to the current state and transitions to the next state." |
| **10** | **Strategy (Duck)** | Swapping game weapons | "`Duck` holds `FlyBehavior` and `QuackBehavior` interfaces instead of hardcoding them. Using `setFlyBehavior()`, we can change how a duck flies at runtime (e.g., `FlyRocketPowered`)." |
| **15** | **Facade (Home Theater)** | One "Movie Mode" button | "`HomeTheaterFacade` provides two simple methods — `watchMovie()` and `endMovie()` — that coordinate 6 complex subsystems (`Amplifier`, `DvdPlayer`, `Projector`, `TheaterLights`, `Screen`, `PopcornPopper`)." |
| **9** | **Spring HR App** | Spring manages `new` for us | "Uses Spring **IoC (Inversion of Control)** and **Dependency Injection**. `applicationContext.xml` defines `Employee` beans and injects them into `HRService`, loaded via `ClassPathXmlApplicationContext`." |

---

# PART 2: IoT FROM SCRATCH (ARDUINO, TINKERCAD & RASPBERRY PI — Q.2)

## A. How Every Arduino Program Works (30-Second Rule)
Every `.ino` sketch has **two functions**:
1. **`void setup()`** — Runs **ONCE** when Arduino turns on. Used for:
   - `Serial.begin(9600);` -> opens communication with your PC's **Serial Monitor** at 9600 bits/sec (`115200` for Wi-Fi ESP8266).
   - `pinMode(pin, OUTPUT);` -> tells Arduino this pin sends power out (e.g., LED, Ultrasonic TRIG).
   - `pinMode(pin, INPUT);` -> tells Arduino this pin reads a sensor (e.g., Touch, Vibration, Ultrasonic ECHO).
2. **`void loop()`** — Runs **FOREVER** in an endless loop:
   - `digitalRead(pin)` -> reads **HIGH (1 / ON / 5V)** or **LOW (0 / OFF / 0V)**.
   - `digitalWrite(pin, HIGH/LOW)` -> turns LED/pin ON or OFF.
   - `analogRead(A0)` -> reads sensor voltage as a number from **0 to 1023** (used for LM35 temp & LDR light).
   - `analogWrite(9, val)` -> **PWM** (dims/brightens LED using values **0 to 255**; only works on `~` pins like `3, 5, 6, 9, 10, 11`).

### Arduino IDE vs Tinkercad (Exam Day Steps)
- **On Real Arduino (Arduino IDE):** Connect USB -> `Tools > Board` (Arduino Uno or NodeMCU 1.0) -> `Tools > Port` (COM...) -> Click **Upload (→)** -> Click **Serial Monitor** (top-right magnifying glass) -> match baud (`9600` or `115200`).
- **On Tinkercad (`tinkercad.com`):** Search **`PVGCOCS`** under People tab (or open Circuits -> New Circuit) -> build circuit -> click **Code** -> change **Blocks** to **Text** -> paste `.ino` code -> click **Start Simulation** -> open **Serial Monitor** at bottom.

### How to Explain Each IoT Slip in Viva

1. **Slips 1 & 12 — Sense Available Networks (ESP8266 Wi-Fi):**
   - *Board:* NodeMCU ESP8266 (has built-in Wi-Fi chip; standard Arduino Uno does NOT have Wi-Fi).
   - *Explain:* "`WiFi.mode(WIFI_STA)` sets Station mode (like a phone searching for routers). `WiFi.scanNetworks()` returns how many networks are nearby, then we loop and print `WiFi.SSID(i)` (name), `WiFi.RSSI(i)` (signal strength in dBm, closer to 0 is stronger), and whether it's Open or Encrypted."

2. **Slips 5 & 16 — Connect to Wi-Fi (ESP8266):**
   - *Explain:* "`WiFi.begin(ssid, password)` starts connecting. The `while (WiFi.status() != WL_CONNECTED)` loop waits until connected, then `WiFi.localIP()` prints the assigned IP address."

3. **Slips 2 & 13 — Ultrasonic Sensor + LED Blink:**
   - *Pins:* `Trig = 9`, `Echo = 10`, `LED = 13`, `VCC = 5V`, `GND = GND`.
   - *Explain:* "HC-SR04 measures distance using sound waves. We send a 10-microsecond pulse on `trigPin`, `pulseIn(echoPin, HIGH)` measures how long the echo takes to bounce back, and `distance = duration * 0.034 / 2` converts time to cm (0.034 cm/µs is speed of sound, divided by 2 for round-trip). If `distance <= 20 cm`, LED blinks!"

4. **Slips 3 & 14 — Vibration Sensor:**
   - *Pins:* `DO = Pin 2`, `LED = Pin 13`.
   - *Explain:* "SW-420 vibration sensor outputs digital `HIGH` when shaken/tapped and `LOW` when still. We read pin 2 with `digitalRead()` and turn the LED ON + alert on Serial Monitor when `HIGH`."

5. **Slips 4 & 15 — Finger / Touch Sensor:**
   - *Pins:* `SIG = Pin 2`, `LED = Pin 13`.
   - *Explain:* "TTP223 capacitive touch sensor senses finger capacitance and outputs `HIGH` on pin 2 when touched, turning ON the LED on pin 13."

6. **Slips 6 & 17 — Temperature Notification (LM35):**
   - *Pins:* `OUT = A0`, `LED/Buzzer = Pin 13`.
   - *Explain:* "LM35 gives 10 millivolts per °C. `analogRead(A0)` returns 0–1023, so `(rawValue / 1024.0) * 5000.0` converts it to millivolts, and dividing by `10.0` gives °C. If temp > 30°C, it prints an alert and turns pin 13 ON." *(Tip: If Tinkercad uses TMP36 instead of LM35, TMP36 formula is `((raw / 1024.0) * 5.0 - 0.5) * 100.0`.)*

7. **Slips 7 & 18 — LDR Vary LED Light Intensity:**
   - *Pins:* `LDR = A0` (voltage divider with 10kΩ resistor to GND), `LED = Pin 9` (PWM `~9`).
   - *Explain:* "LDR is a Light Dependent Resistor whose resistance drops in bright light. `analogRead(A0)` reads 0–1023, `map(ldrValue, 0, 1023, 255, 0)` maps it inversely to PWM 0–255 (dark room = bright LED, bright room = dim LED), and `analogWrite(9, brightness)` controls brightness."

---

## B. How Raspberry Pi Works (Slips 8, 9, 10, 11, 19, 20)
Raspberry Pi is a **mini Linux computer** (not a microcontroller like Arduino). You open the black **Terminal** icon (`>_`) or **Thonny Python IDE**.

- **Slips 8 & 19 (Linux Commands):**
  - *Files:* `ls` (list), `cd` (change folder), `touch` (empty file), `mkdir` (create folder), `rmdir` (remove empty folder), `mv` (move/rename), `rm` (delete).
  - *Read/Help:* `cat` (print file), `more` / `less` (page by page, press `q` to quit), `man` (manual).
  - *Compress:* `tar -cvf a.tar file` (bundle), `gzip a.tar` (compress).
  - *System/Net:* `ps` (running processes), `sudo` (run as admin), `crontab -l` / `-e` (schedule jobs), `chown` (change owner), `chgrp` (change group), `ping` (test internet/network).
- **Slips 9, 10, 20 (Pi Python):** Run with `python3 filename.py` (or F5 in Thonny).
- **Slip 11 (Pi GPIO LED & Switches):**
  - `GPIO.setmode(GPIO.BCM)` uses **GPIO numbers** (`17`, `27`, `23`, `24`), NOT physical pin numbers (`11`, `13`, `16`, `18`).
  - `GPIO.setup(pin, GPIO.OUT)` for LEDs; `GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)` for Switches (reads `LOW` when pressed!).
  - `GPIO.cleanup()` in `finally:` resets pins safely when exiting.

---

# PART 3: TOP 15 VIVA QUESTIONS (CRISP 1-LINE ANSWERS)

1. **What is a Design Pattern?** A reusable, proven solution to a common software design problem (Types: Creational, Structural, Behavioral).
2. **Difference between Factory Method and Abstract Factory?** Factory Method uses inheritance (subclass creates *one* product); Abstract Factory uses composition (creates a *family* of related products).
3. **Why `volatile` and `synchronized` in Singleton?** `volatile` prevents threads from reading half-initialized objects from CPU cache; `synchronized` ensures only one thread creates the instance.
4. **Difference between `Enumeration` and `Iterator`?** `Enumeration` is legacy (read-only: `hasMoreElements`, `nextElement`); `Iterator` is modern and adds `remove()`.
5. **Difference between Class Adapter and Object Adapter?** Class Adapter uses **inheritance** (`extends Adaptee`); Object Adapter uses **composition** (holds a reference to Adaptee).
6. **Difference between Decorator and Adapter?** Adapter *changes* the interface; Decorator keeps the *same* interface and adds extra behavior.
7. **Difference between State and Strategy Pattern?** Both hold a reference to an interface, but **Strategy** lets the client swap algorithms from outside, while **State** transitions automatically inside based on conditions.
8. **Why is `java.util.Observable` deprecated in Java 9+?** Because it is a class (so you can't extend another class) and lacks thread-safety/type-safety; `PropertyChangeListener` or custom Observer is preferred now.
9. **What is IoC (Inversion of Control) / Dependency Injection in Spring?** Instead of Java classes creating their own dependencies with `new`, the Spring container creates and injects them from XML/annotations.
10. **Difference between Arduino and Raspberry Pi?** Arduino is a **microcontroller** (runs 1 C/C++ sketch directly on hardware, has analog pins); Raspberry Pi is a **full Linux computer** (runs an OS, Python, multitasking, no built-in analog pins).
11. **What is `9600` in `Serial.begin(9600)`?** The baud rate — communication speed (9600 bits per second) between Arduino and the computer's Serial Monitor.
12. **What is PWM (`analogWrite`)?** Pulse Width Modulation — rapidly switching a digital pin ON/OFF to simulate analog voltage (0 to 255) for dimming LEDs or controlling motor speed.
13. **Why use a 220Ω resistor with an LED?** To limit electric current so the LED doesn't burn out.
14. **Difference between `GPIO.BOARD` and `GPIO.BCM`?** `BOARD` uses physical pin numbers (1–40); `BCM` uses Broadcom chip GPIO numbers (like GPIO 17 = physical pin 11).
15. **Difference between `chown`, `chgrp`, and `chmod` in Linux?** `chown` changes file owner, `chgrp` changes group, `chmod` changes read/write/execute permissions.
