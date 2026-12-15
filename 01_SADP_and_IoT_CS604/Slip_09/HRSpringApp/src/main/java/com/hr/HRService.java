package com.hr;

import java.util.List;

public class HRService {
    private List<Employee> employees;

    public void setEmployees(List<Employee> employees) {
        this.employees = employees;
    }

    public void showAllEmployees() {
        System.out.println("--- HR Employee Directory ---");
        for (Employee e : employees) {
            System.out.println(e);
        }
    }

    public void giveRaise(int empId, double bonus) {
        for (Employee e : employees) {
            if (e.getId() == empId) {
                e.setSalary(e.getSalary() + bonus);
                System.out.println("Updated salary for " + e.getName() + ": " + e.getSalary());
            }
        }
    }
}
