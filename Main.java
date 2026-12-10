

import java.util.ArrayList;
import java.util.Scanner;

public class Main {
    
    // This ArrayList will hold all our tasks
    static ArrayList<Task> taskList = new ArrayList<>();
    static Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        boolean running = true;

        while (running) {
            System.out.println("\n--- JAVA TASK MANAGER ---");
            System.out.println("1. Add a Task");
            System.out.println("2. View All Tasks");
            System.out.println("3. Mark Task as Completed");
            System.out.println("4. Quit");
            System.out.print("Choose an option: ");

            String choice = scanner.nextLine();

            switch (choice) {
                case "1":
                    addTask();
                    break;
                case "2":
                    viewTasks();
                    break;
                case "3":
                    completeTask();
                    break;
                case "4":
                    running = false;
                    System.out.println("Goodbye!");
                    break;
                default:
                    System.out.println("Invalid choice. Please enter 1, 2, 3, or 4.");
            }
        }
        scanner.close();
    }

    // Method to add a task
    public static void addTask() {
        System.out.print("Enter the task title: ");
        String title = scanner.nextLine();
        // Create a new Task object and add it to the list
        taskList.add(new Task(title));
        System.out.println(" Task added successfully!");
    }

    // Method to view all tasks
    public static void viewTasks() {
        if (taskList.isEmpty()) {
            System.out.println("Your task list is empty.");
            return;
        }
        
        System.out.println("\nYOUR TASKS:");
        // Loop through the ArrayList
        for (int i = 0; i < taskList.size(); i++) {
            // (i + 1) so it starts at 1 instead of 0
            System.out.println((i + 1) + ". " + taskList.get(i).toString());
        }
    }

    // Method to mark a task as complete
    public static void completeTask() {
        viewTasks(); // Show them the list first
        if (taskList.isEmpty()) return;

        System.out.print("Enter the number of the task to complete: ");
        try {
            int taskNumber = Integer.parseInt(scanner.nextLine());
            
            // Convert the user input (1, 2, 3) to ArrayList index (0, 1, 2)
            int index = taskNumber - 1; 
            
            if (index >= 0 && index < taskList.size()) {
                taskList.get(index).markCompleted();
                System.out.println("🎉 Task marked as completed!");
            } else {
                System.out.println("Invalid task number.");
            }
        } catch (NumberFormatException e) {
            System.out.println("Error: Please enter a valid number.");
        }
    }
}
