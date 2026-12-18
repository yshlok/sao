package com.demo;

import org.apache.commons.lang3.StringUtils;

public class App {
    public static void main(String[] args) {
        String text = "DevOps Maven Demo";
        System.out.println("Original : " + text);
        System.out.println("Reversed : " + StringUtils.reverse(text));
    }
}
