package com.hr;

import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class HRApp {
    public static void main(String[] args) {
        ApplicationContext context = new ClassPathXmlApplicationContext("applicationContext.xml");
        HRService hr = (HRService) context.getBean("hrService");

        hr.showAllEmployees();
        hr.giveRaise(101, 5000);
        hr.showAllEmployees();
    }
}
