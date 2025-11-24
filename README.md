In this assignment, you will practice using nested conditionals (if, elif, else) in Python. Each task is a separate script, and your goal is to complete the missing logic so that all automated tests pass.
	Do not modify the /tests or .github/workflows files.
	•	Your work is inside the /assignments folder.
	•	Each script contains a TODO comment where you must implement the nested conditional logic.

## ⚙️ How to Complete Each Assignment
1. *Open the assignment script*

    Example: assignments/assignment1.py

    You will see something like:
    ```python
    age = int(input("Enter your age: "))
    membership = input("Enter membership type (regular/premium): ").lower()
    
    # TODO: Write nested conditionals to determine the discount
    ```
2. Understand the requirements 
Read the task description (inside the script or README):
	•	Assignment 1: Determine the correct discount based on age and membership.
	•	Assignment 2: Calculate final grade after adding bonus points.
	•	Assignment 3: Validate a password based on length and number inclusion.
3. Implement the nested conditional logic
	•	Use if / elif / else statements.
	•	You can nest if statements inside another if to handle multiple conditions.
	•	Example pseudocode:
    ``` python 
    if age < 18:
        print("Child discount")
    else:
        if membership == "premium":
            print("Premium adult discount")
        elif membership == "regular":
            print("No discount")
        else:
            print("Invalid membership type")
   ```

4. Run your code locally (optional)
5. Push your code to GitHub
    
    ```bash
    git add .
    git commit -m "Add assignment1.py"
    git push origin main
   ```
   
6. **Tips**
	1.	Indentation matters! Python uses indentation to define nested blocks.
	2.	Lowercase inputs if the instructions suggest it (starter code usually does input().lower()).
	3.	Test edge cases manually if unsure (e.g., invalid inputs, boundary ages, etc.).
	4.	Read TODO comments carefully — they explain what part you need to complete.
	5.	Do not change file names — GitHub Actions looks for the exact scripts in /assignments.
