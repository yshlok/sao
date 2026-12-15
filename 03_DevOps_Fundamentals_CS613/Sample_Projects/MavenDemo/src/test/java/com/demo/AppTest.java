package com.demo;

import org.junit.Test;
import static org.junit.Assert.*;

public class AppTest {
    @Test
    public void testApp() {
        String text = "DevOps";
        assertEquals(6, text.length());
        assertTrue(text.contains("Dev"));
    }
}
