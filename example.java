// ============================================================================
// JAVA CHEAT SHEET - Programming and Systems Development Exam
// ============================================================================
// This cheat sheet covers all Java/OOP operations you'll need for your exam
// Package: petcare (as per exam requirements)
// ============================================================================

package petcare;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

// ============================================================================
// 1. ENUM TYPES
// ============================================================================

// --- Basic enum definition ---
public enum AnimalSize {
    SMALL, MEDIUM, LARGE
}

// --- Enum with custom values ---
public enum Priority {
    LOW(1), MEDIUM(2), HIGH(3);
    
    private final int value;
    
    Priority(int value) {
        this.value = value;
    }
    
    public int getValue() {
        return value;
    }
}

// --- Using enums ---
// AnimalSize size = AnimalSize.SMALL;
// if (size == AnimalSize.LARGE) { ... }


// ============================================================================
// 2. CLASS DEFINITION WITH PROPERTIES
// ============================================================================

public class Animal {
    // --- Instance variables (properties) ---
    private String name;
    private AnimalSize size;
    private int minTemp;
    private int maxTemp;
    
    // --- Constructor (all properties) ---
    public Animal(String name, AnimalSize size, int minTemp, int maxTemp) {
        // Validate before setting
        if (name == null || name.length() < 3) {
            throw new IllegalArgumentException("Name must be at least 3 characters");
        }
        if (minTemp < 0 || minTemp > 50) {
            throw new IllegalArgumentException("Min temp must be 0-50");
        }
        if (maxTemp < 0 || maxTemp > 50) {
            throw new IllegalArgumentException("Max temp must be 0-50");
        }
        if (minTemp > maxTemp) {
            throw new IllegalArgumentException("Min temp cannot exceed max temp");
        }
        
        this.name = name;
        this.size = size;
        this.minTemp = minTemp;
        this.maxTemp = maxTemp;
    }
    
    // --- Getter methods ---
    public String getName() {
        return name;
    }
    
    public AnimalSize getSize() {
        return size;
    }
    
    public int getMinTemp() {
        return minTemp;
    }
    
    public int getMaxTemp() {
        return maxTemp;
    }
    
    // --- Setter methods (with validation) ---
    public void setName(String name) {
        if (name == null || name.length() < 3) {
            throw new IllegalArgumentException("Name must be at least 3 characters");
        }
        this.name = name;
    }
    
    public void setSize(AnimalSize size) {
        this.size = size;
    }
    
    public void setMinTemp(int minTemp) {
        if (minTemp < 0 || minTemp > 50) {
            throw new IllegalArgumentException("Min temp must be 0-50");
        }
        if (minTemp > this.maxTemp) {
            throw new IllegalArgumentException("Min temp cannot exceed max temp");
        }
        this.minTemp = minTemp;
    }
    
    public void setMaxTemp(int maxTemp) {
        if (maxTemp < 0 || maxTemp > 50) {
            throw new IllegalArgumentException("Max temp must be 0-50");
        }
        if (maxTemp < this.minTemp) {
            throw new IllegalArgumentException("Max temp cannot be less than min temp");
        }
        this.maxTemp = maxTemp;
    }
    
    // --- toString() method ---
    @Override
    public String toString() {
        return "Animal{name='" + name + "', size=" + size + 
               ", tempRange=" + minTemp + "-" + maxTemp + "}";
    }
    
    // --- equals() and hashCode() methods ---
    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (obj == null || getClass() != obj.getClass()) return false;
        Animal animal = (Animal) obj;
        return size == animal.size && Objects.equals(name, animal.name);
    }
    
    @Override
    public int hashCode() {
        return Objects.hash(name, size);
    }
}


// ============================================================================
// 3. ENCLOSURE CLASS (COMPOSITION)
// ============================================================================

public class Enclosure {
    // --- Instance variables ---
    private final AnimalSize size;          // final = cannot change after construction
    private final int temperature;
    private final int runningCost;
    private Animal occupant;                // Can be null
    
    // --- Constructor ---
    public Enclosure(AnimalSize size, int temperature, int runningCost) {
        this.size = size;
        this.temperature = temperature;
        this.runningCost = runningCost;
        this.occupant = null;  // Initially empty
    }
    
    // --- Getter methods (no setters for final variables) ---
    public AnimalSize getSize() {
        return size;
    }
    
    public int getTemperature() {
        return temperature;
    }
    
    public int getRunningCost() {
        return runningCost;
    }
    
    public Animal getOccupant() {
        return occupant;
    }
    
    // --- Check compatibility method ---
    public boolean checkCompatibility(Animal animal) {
        // Check size compatibility (enclosure must be >= animal size)
        boolean sizeOk = false;
        if (this.size == AnimalSize.LARGE) {
            sizeOk = true;  // Large enclosure fits all sizes
        } else if (this.size == AnimalSize.MEDIUM) {
            sizeOk = (animal.getSize() == AnimalSize.SMALL || 
                     animal.getSize() == AnimalSize.MEDIUM);
        } else {  // SMALL
            sizeOk = (animal.getSize() == AnimalSize.SMALL);
        }
        
        // Check temperature compatibility
        boolean tempOk = (this.temperature >= animal.getMinTemp() && 
                         this.temperature <= animal.getMaxTemp());
        
        return sizeOk && tempOk;
    }
    
    // --- Add animal method ---
    public void addAnimal(Animal animal) {
        // Check if enclosure is already occupied
        if (this.occupant != null) {
            throw new IllegalArgumentException("Enclosure already has an animal");
        }
        
        // Check compatibility
        if (!checkCompatibility(animal)) {
            throw new IllegalArgumentException("Animal is not compatible with this enclosure");
        }
        
        this.occupant = animal;
    }
    
    // --- Remove animal method ---
    public void removeAnimal() {
        this.occupant = null;
    }
    
    // --- Check if empty ---
    public boolean isEmpty() {
        return this.occupant == null;
    }
    
    @Override
    public String toString() {
        String occupantStr = (occupant != null) ? occupant.toString() : "Empty";
        return "Enclosure{size=" + size + ", temp=" + temperature + 
               ", cost=" + runningCost + ", occupant=" + occupantStr + "}";
    }
}


// ============================================================================
// 4. SERVICE CLASS (COLLECTION MANAGEMENT)
// ============================================================================

public class PetService {
    // --- Instance variable: collection of enclosures ---
    private List<Enclosure> enclosures;
    
    // --- Constructor ---
    public PetService() {
        this.enclosures = new ArrayList<>();
    }
    
    // --- Add enclosure ---
    public void addEnclosure(Enclosure enclosure) {
        this.enclosures.add(enclosure);
    }
    
    // --- Print all enclosures ---
    public void printAllEnclosures() {
        System.out.println("=== All Enclosures ===");
        for (Enclosure enclosure : enclosures) {
            System.out.println(enclosure);
        }
    }
    
    // --- Allocate animal to best enclosure ---
    public boolean allocateAnimal(Animal animal) {
        Enclosure bestEnclosure = null;
        int lowestCost = Integer.MAX_VALUE;
        
        // Find compatible enclosure with lowest running cost
        for (Enclosure enclosure : enclosures) {
            // Check if empty and compatible
            if (enclosure.isEmpty() && enclosure.checkCompatibility(animal)) {
                if (enclosure.getRunningCost() < lowestCost) {
                    lowestCost = enclosure.getRunningCost();
                    bestEnclosure = enclosure;
                }
            }
        }
        
        // If found, add animal to best enclosure
        if (bestEnclosure != null) {
            bestEnclosure.addAnimal(animal);
            return true;
        }
        
        return false;  // No suitable enclosure found
    }
    
    // --- Remove animal from service ---
    public void removeAnimal(Animal animal) {
        for (Enclosure enclosure : enclosures) {
            if (!enclosure.isEmpty() && enclosure.getOccupant().equals(animal)) {
                enclosure.removeAnimal();
                return;  // Animal found and removed
            }
        }
        
        // If we get here, animal was not found
        throw new IllegalArgumentException("Animal not found in any enclosure");
    }
    
    // --- Get total running costs ---
    public int getTotalRunningCost() {
        int total = 0;
        for (Enclosure enclosure : enclosures) {
            if (!enclosure.isEmpty()) {
                total += enclosure.getRunningCost();
            }
        }
        return total;
    }
    
    // --- Count occupied enclosures ---
    public int getOccupiedCount() {
        int count = 0;
        for (Enclosure enclosure : enclosures) {
            if (!enclosure.isEmpty()) {
                count++;
            }
        }
        return count;
    }
}


// ============================================================================
// 5. MAIN CLASS (FOR TESTING)
// ============================================================================

public class Main {
    public static void main(String[] args) {
        // Create pet service
        PetService service = new PetService();
        
        // Create enclosures
        Enclosure enc1 = new Enclosure(AnimalSize.SMALL, 20, 50);
        Enclosure enc2 = new Enclosure(AnimalSize.MEDIUM, 22, 75);
        Enclosure enc3 = new Enclosure(AnimalSize.LARGE, 25, 100);
        
        // Add enclosures to service
        service.addEnclosure(enc1);
        service.addEnclosure(enc2);
        service.addEnclosure(enc3);
        
        // Create animals
        Animal dog = new Animal("Buddy", AnimalSize.MEDIUM, 18, 25);
        Animal cat = new Animal("Whiskers", AnimalSize.SMALL, 20, 24);
        
        // Allocate animals
        boolean dogAllocated = service.allocateAnimal(dog);
        boolean catAllocated = service.allocateAnimal(cat);
        
        System.out.println("Dog allocated: " + dogAllocated);
        System.out.println("Cat allocated: " + catAllocated);
        
        // Print all enclosures
        service.printAllEnclosures();
        
        // Remove an animal
        service.removeAnimal(cat);
        System.out.println("\nAfter removing cat:");
        service.printAllEnclosures();
    }
}


// ============================================================================
// 6. COMMON PATTERNS AND TECHNIQUES
// ============================================================================

// --- PATTERN 1: Input validation in constructor ---
public class Example1 {
    private String name;
    
    public Example1(String name) {
        if (name == null || name.trim().isEmpty()) {
            throw new IllegalArgumentException("Name cannot be empty");
        }
        this.name = name;
    }
}

// --- PATTERN 2: Input validation in setter ---
public class Example2 {
    private int age;
    
    public void setAge(int age) {
        if (age < 0 || age > 120) {
            throw new IllegalArgumentException("Invalid age");
        }
        this.age = age;
    }
}

// --- PATTERN 3: Searching through collection ---
public class Example3 {
    public Animal findAnimalByName(List<Animal> animals, String name) {
        for (Animal animal : animals) {
            if (animal.getName().equals(name)) {
                return animal;
            }
        }
        return null;  // Not found
    }
}

// --- PATTERN 4: Finding best match based on criteria ---
public class Example4 {
    public Enclosure findCheapestEnclosure(List<Enclosure> enclosures) {
        Enclosure cheapest = null;
        int lowestCost = Integer.MAX_VALUE;
        
        for (Enclosure enclosure : enclosures) {
            if (enclosure.getRunningCost() < lowestCost) {
                lowestCost = enclosure.getRunningCost();
                cheapest = enclosure;
            }
        }
        
        return cheapest;
    }
}

// --- PATTERN 5: Collection operations ---
public class Example5 {
    private List<String> items = new ArrayList<>();
    
    // Add item
    public void addItem(String item) {
        items.add(item);
    }
    
    // Remove item
    public void removeItem(String item) {
        items.remove(item);
    }
    
    // Check if contains
    public boolean contains(String item) {
        return items.contains(item);
    }
    
    // Get size
    public int getSize() {
        return items.size();
    }
    
    // Clear all
    public void clear() {
        items.clear();
    }
    
    // Iterate through items
    public void printAll() {
        for (String item : items) {
            System.out.println(item);
        }
    }
}


// ============================================================================
// 7. COMPARISON AND SORTING
// ============================================================================

// --- Implementing Comparable for natural ordering ---
public class Student implements Comparable<Student> {
    private String name;
    private int grade;
    
    public Student(String name, int grade) {
        this.name = name;
        this.grade = grade;
    }
    
    @Override
    public int compareTo(Student other) {
        // Sort by grade (ascending)
        return Integer.compare(this.grade, other.grade);
    }
    
    // Getters...
    public String getName() { return name; }
    public int getGrade() { return grade; }
}

// --- Usage ---
// List<Student> students = new ArrayList<>();
// students.add(new Student("Alice", 85));
// students.add(new Student("Bob", 92));
// Collections.sort(students);  // Sorts by grade


// ============================================================================
// 8. STATIC METHODS AND VARIABLES
// ============================================================================

public class Counter {
    // --- Static variable (shared across all instances) ---
    private static int count = 0;
    
    // --- Instance variable (unique to each instance) ---
    private int id;
    
    public Counter() {
        count++;
        this.id = count;
    }
    
    // --- Static method (can be called without instance) ---
    public static int getCount() {
        return count;
    }
    
    // --- Instance method ---
    public int getId() {
        return id;
    }
}

// --- Usage ---
// Counter c1 = new Counter();
// Counter c2 = new Counter();
// System.out.println(Counter.getCount());  // 2


// ============================================================================
// 9. INHERITANCE
// ============================================================================

// --- Parent class ---
public class Animal {
    protected String name;  // protected = accessible in subclasses
    
    public Animal(String name) {
        this.name = name;
    }
    
    public void makeSound() {
        System.out.println("Some sound");
    }
    
    public String getName() {
        return name;
    }
}

// --- Child class ---
public class Dog extends Animal {
    private String breed;
    
    public Dog(String name, String breed) {
        super(name);  // Call parent constructor
        this.breed = breed;
    }
    
    @Override  // Override parent method
    public void makeSound() {
        System.out.println("Woof!");
    }
    
    public String getBreed() {
        return breed;
    }
}


// ============================================================================
// 10. QUICK REFERENCE - MOST COMMON OPERATIONS FOR YOUR EXAM
// ============================================================================

/*
ENUM DEFINITION:
    public enum AnimalSize {
        SMALL, MEDIUM, LARGE
    }

CLASS WITH PROPERTIES:
    public class Animal {
        private String name;
        private AnimalSize size;
        
        public Animal(String name, AnimalSize size) {
            this.name = name;
            this.size = size;
        }
        
        public String getName() { return name; }
        public void setName(String name) { this.name = name; }
    }

VALIDATION IN CONSTRUCTOR:
    public Animal(String name) {
        if (name == null || name.length() < 3) {
            throw new IllegalArgumentException("Invalid name");
        }
        this.name = name;
    }

EQUALS AND HASHCODE:
    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (obj == null || getClass() != obj.getClass()) return false;
        Animal animal = (Animal) obj;
        return size == animal.size && Objects.equals(name, animal.name);
    }
    
    @Override
    public int hashCode() {
        return Objects.hash(name, size);
    }

TOSTRING:
    @Override
    public String toString() {
        return "Animal{name='" + name + "', size=" + size + "}";
    }

COLLECTION MANAGEMENT:
    private List<Enclosure> enclosures = new ArrayList<>();
    
    public void add(Enclosure e) { enclosures.add(e); }
    
    public void remove(Enclosure e) { enclosures.remove(e); }
    
    public void printAll() {
        for (Enclosure e : enclosures) {
            System.out.println(e);
        }
    }

FIND BEST MATCH:
    Enclosure best = null;
    int lowestCost = Integer.MAX_VALUE;
    
    for (Enclosure e : enclosures) {
        if (e.isEmpty() && e.checkCompatibility(animal)) {
            if (e.getRunningCost() < lowestCost) {
                lowestCost = e.getRunningCost();
                best = e;
            }
        }
    }
*/

// ============================================================================
// Java Cheat Sheet Complete!
// ============================================================================
