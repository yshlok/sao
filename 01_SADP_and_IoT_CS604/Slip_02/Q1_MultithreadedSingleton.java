// Thread-safe Singleton using Double-Checked Locking
class ThreadSafeSingleton {
    // volatile ensures changes are immediately visible across all threads
    private static volatile ThreadSafeSingleton instance;

    // Private constructor prevents instantiation from other classes
    private ThreadSafeSingleton() {
        System.out.println("Singleton Instance Created by: " + Thread.currentThread().getName());
    }

    public static ThreadSafeSingleton getInstance() {
        if (instance == null) {
            synchronized (ThreadSafeSingleton.class) {
                if (instance == null) {
                    instance = new ThreadSafeSingleton();
                }
            }
        }
        return instance;
    }

    public void showMessage(String threadName) {
        System.out.println(threadName + " got instance with hashCode: " + this.hashCode());
    }
}

public class Q1_MultithreadedSingleton {
    public static void main(String[] args) {
        Runnable task = () -> {
            ThreadSafeSingleton obj = ThreadSafeSingleton.getInstance();
            obj.showMessage(Thread.currentThread().getName());
        };

        Thread t1 = new Thread(task, "Thread-1");
        Thread t2 = new Thread(task, "Thread-2");
        Thread t3 = new Thread(task, "Thread-3");

        t1.start();
        t2.start();
        t3.start();
    }
}
