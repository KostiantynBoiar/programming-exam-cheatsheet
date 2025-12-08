# MOCK EXAM 1 - COMPLETE SOLUTION
## Practice Exam Task 3: Student Height Logger

**Total Time:** 60 minutes  
**Topics Covered:** CSV Files, Pandas, NumPy, Matplotlib

---

## 📋 EXAM REQUIREMENTS

### Task 1: CSV File Setup
- Create heights.csv with columns: Name, Height
- Don't overwrite if file exists, append instead
- Print confirmation messages

### Task 2: Data Entry
- Prompt user for name and height
- User can quit by typing 'q'
- Append each record to CSV

### Task 3: Summary Statistics
- Read CSV into DataFrame
- Print: total records, average, min, max heights
- Save summary to height_summary.txt

### Task 4: Visualization
- Create histogram of height distribution
- Title: "Height Distribution"
- X-axis: Height (cm)
- Y-axis: Frequency

---

## 💻 COMPLETE SOLUTION

```python
# ============================================================================
# SOLUTION: Practice Exam Task 3 - Student Height Logger
# ============================================================================
# This solution covers all 4 tasks:
# Task 1: CSV File Setup
# Task 2: Data Entry
# Task 3: Summary Statistics
# Task 4: Visualization
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================================
# TASK 1: CSV FILE SETUP
# ============================================================================

filename = 'heights.csv'

# Check if file exists
if not os.path.exists(filename):
    # Create new file with headers
    df = pd.DataFrame(columns=['Name', 'Height'])
    df.to_csv(filename, index=False)
    print(f"Created new file: {filename}")
else:
    print(f"File {filename} already exists. Ready for appending.")

# ============================================================================
# TASK 2: DATA ENTRY
# ============================================================================

print("\n=== Task 2: Data Entry ===")

# Open file for appending
while True:
    name = input("Enter name (or 'q' to quit): ")
    
    # Check if user wants to quit
    if name.lower() == 'q':
        break
    
    # Get height
    try:
        height = int(input("Enter height (cm): "))
        
        # Append to CSV file
        new_data = pd.DataFrame({'Name': [name], 'Height': [height]})
        new_data.to_csv(filename, mode='a', header=False, index=False)
        
    except ValueError:
        print("Invalid height. Please enter a number.")

print(f"\nData saved to {filename}")

# ============================================================================
# TASK 3: SUMMARY STATISTICS
# ============================================================================

print("\n=== Task 3: Summary Statistics ===")

# Read the CSV file
df = pd.read_csv(filename)

# Calculate statistics
total_records = len(df)
average_height = df['Height'].mean()
min_height = df['Height'].min()
max_height = df['Height'].max()

# Print statistics
print(f"Total records: {total_records}")
print(f"Average height: {average_height:.2f} cm")
print(f"Minimum height: {min_height} cm")
print(f"Maximum height: {max_height} cm")

# Save statistics to text file
with open('height_summary.txt', 'w') as f:
    f.write("Height Summary Statistics\n")
    f.write("=" * 40 + "\n")
    f.write(f"Total records: {total_records}\n")
    f.write(f"Average height: {average_height:.2f} cm\n")
    f.write(f"Minimum height: {min_height} cm\n")
    f.write(f"Maximum height: {max_height} cm\n")

print("\nSummary saved to height_summary.txt")

# ============================================================================
# TASK 4: VISUALIZATION
# ============================================================================

print("\n=== Task 4: Visualization ===")

# Create histogram
plt.figure(figsize=(10, 6))
plt.hist(df['Height'], bins=5, edgecolor='black', color='skyblue')
plt.xlabel('Height (cm)')
plt.ylabel('Frequency')
plt.title('Height Distribution')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('height_distribution.png')
plt.show()

print("Histogram saved as height_distribution.png")
print("\n=== All tasks completed successfully! ===")
```

---

## 📊 EXPECTED OUTPUT

### Console Output:
```
Created new file: heights.csv

=== Task 2: Data Entry ===
Enter name (or 'q' to quit): Amy
Enter height (cm): 165
Enter name (or 'q' to quit): Ben
Enter height (cm): 172
Enter name (or 'q' to quit): Ali
Enter height (cm): 166
Enter name (or 'q' to quit): Yin
Enter height (cm): 180
Enter name (or 'q' to quit): Mohammed
Enter height (cm): 170
Enter name (or 'q' to quit): Gus
Enter height (cm): 182
Enter name (or 'q' to quit): q

Data saved to heights.csv

=== Task 3: Summary Statistics ===
Total records: 6
Average height: 172.50 cm
Minimum height: 165 cm
Maximum height: 182 cm

Summary saved to height_summary.txt

=== Task 4: Visualization ===
Histogram saved as height_distribution.png

=== All tasks completed successfully! ===
```

### Generated Files:

#### heights.csv
```
Name,Height
Amy,165
Ben,172
Ali,166
Yin,180
Mohammed,170
Gus,182
```

#### height_summary.txt
```
Height Summary Statistics
========================================
Total records: 6
Average height: 172.50 cm
Minimum height: 165 cm
Maximum height: 182 cm
```

#### height_distribution.png
- Histogram with 5 bins
- Blue bars with black edges
- Title: "Height Distribution"
- X-axis labeled: "Height (cm)"
- Y-axis labeled: "Frequency"

---

## 🎯 KEY CONCEPTS EXPLAINED

### Task 1: File Handling
```python
# Check if file exists
if not os.path.exists(filename):
    # Create new file
    df = pd.DataFrame(columns=['Name', 'Height'])
    df.to_csv(filename, index=False)
```
**Why:** Prevents overwriting existing data

### Task 2: Appending to CSV
```python
new_data = pd.DataFrame({'Name': [name], 'Height': [height]})
new_data.to_csv(filename, mode='a', header=False, index=False)
```
**Key parameters:**
- `mode='a'` - Append mode (don't overwrite)
- `header=False` - Don't write column names again
- `index=False` - Don't write row numbers

### Task 3: Statistics with Pandas
```python
total_records = len(df)           # Count rows
average_height = df['Height'].mean()   # Calculate mean
min_height = df['Height'].min()        # Find minimum
max_height = df['Height'].max()        # Find maximum
```

### Task 4: Histogram
```python
plt.hist(df['Height'], bins=5, edgecolor='black', color='skyblue')
plt.xlabel('Height (cm)')
plt.ylabel('Frequency')
plt.title('Height Distribution')
plt.show()
```
**Parameters:**
- `bins=5` - Number of bars/categories
- `edgecolor='black'` - Black borders
- `color='skyblue'` - Fill color

---

## ⚠️ COMMON MISTAKES TO AVOID

### ❌ Mistake 1: Overwriting file each time
```python
# WRONG - This overwrites the file
df.to_csv(filename, index=False)
```
```python
# CORRECT - Use mode='a' to append
df.to_csv(filename, mode='a', header=False, index=False)
```

### ❌ Mistake 2: Writing headers when appending
```python
# WRONG - Headers appear multiple times
df.to_csv(filename, mode='a', index=False)
```
```python
# CORRECT - Set header=False when appending
df.to_csv(filename, mode='a', header=False, index=False)
```

### ❌ Mistake 3: Not handling invalid input
```python
# WRONG - Crashes if user enters non-number
height = int(input("Enter height (cm): "))
```
```python
# CORRECT - Use try-except
try:
    height = int(input("Enter height (cm): "))
except ValueError:
    print("Invalid height. Please enter a number.")
```

### ❌ Mistake 4: Forgetting to close plot
```python
# WRONG - Plot might not appear or save
plt.hist(df['Height'])
```
```python
# CORRECT - Always use show() or savefig()
plt.hist(df['Height'])
plt.savefig('plot.png')  # Save first
plt.show()               # Then display
```

---

## 📝 ALTERNATIVE SOLUTIONS

### Alternative 1: Using NumPy for statistics
```python
import numpy as np

heights = df['Height'].values  # Convert to NumPy array
average = np.mean(heights)
minimum = np.min(heights)
maximum = np.max(heights)
std_dev = np.std(heights)      # Bonus: standard deviation
```

### Alternative 2: Using context manager for file writing
```python
with open('height_summary.txt', 'w') as f:
    f.write(f"Total records: {total_records}\n")
    f.write(f"Average: {average_height:.2f}\n")
# File automatically closes when 'with' block ends
```

### Alternative 3: More detailed histogram
```python
plt.figure(figsize=(12, 6))
plt.hist(df['Height'], bins=10, edgecolor='black', 
         color='steelblue', alpha=0.7)
plt.xlabel('Height (cm)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.title('Height Distribution', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('height_distribution.png', dpi=300)
plt.show()
```

---

## 🔍 TESTING YOUR SOLUTION

### Test Case 1: Fresh start
1. Delete heights.csv if it exists
2. Run program
3. Expected: "Created new file: heights.csv"

### Test Case 2: Appending
1. Run program again with same file
2. Expected: "File heights.csv already exists. Ready for appending."
3. Add more records
4. Verify CSV has all records (old + new)

### Test Case 3: Invalid input
1. Enter non-numeric height
2. Expected: "Invalid height. Please enter a number."
3. Program should continue, not crash

### Test Case 4: Empty quit
1. Type 'q' immediately
2. Expected: Program quits gracefully
3. Files still generated correctly

---

## 💡 EXAM TIPS

### Time Management:
- Task 1: 5 minutes
- Task 2: 10 minutes
- Task 3: 10 minutes
- Task 4: 10 minutes
- Testing: 5 minutes

### Quick Checklist:
- [ ] Import all required libraries at top
- [ ] Check file exists before creating
- [ ] Use mode='a' for appending
- [ ] Set header=False when appending
- [ ] Calculate all required statistics
- [ ] Save summary to .txt file
- [ ] Create histogram with correct labels
- [ ] Save histogram as .png file
- [ ] Test with the provided sample data

### Remember:
✅ **File names matter**: heights.csv, height_summary.txt  
✅ **Labels matter**: Exact titles and axis labels  
✅ **Statistics matter**: Mean, min, max all required  
✅ **Format matters**: .2f for 2 decimal places  

---

## 🎓 MARKING SCHEME (Estimated)

**Task 1 - CSV Setup [5 marks]:**
- Create file with correct headers: 2 marks
- Check file exists: 2 marks
- Print confirmation: 1 mark

**Task 2 - Data Entry [6 marks]:**
- Input loop: 2 marks
- Quit on 'q': 1 mark
- Append to CSV correctly: 2 marks
- Confirmation message: 1 mark

**Task 3 - Statistics [7 marks]:**
- Read CSV: 1 mark
- Calculate statistics: 3 marks
- Print results: 1 mark
- Save to text file: 2 marks

**Task 4 - Visualization [7 marks]:**
- Create histogram: 3 marks
- Correct labels: 2 marks
- Correct appearance: 1 mark
- Save to file: 1 mark

**Total: 25 marks**

---

## 🚀 READY TO GO!

This solution provides:
✅ Complete working code  
✅ Detailed explanations  
✅ Common mistakes to avoid  
✅ Alternative approaches  
✅ Testing strategies  

**Good luck! 🎉**
