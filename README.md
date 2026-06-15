# Aayu Language 🚀

**Aayu** is a brand new, highly readable, intent-driven programming language designed to bridge the gap between human thought and executable code.

## 🧠 How it Works

Aayu follows a clean, modern compilation pipeline:
**Human Intent** → **Aayu Code** → **AST (Abstract Syntax Tree)** → **Execution**

The language features a custom lexer, parser, and interpreter, enabling features like structured records, variable declarations, loops, error handling, file I/O operations, and tasks (functions) in a natural syntax.

---

## 📂 Projects

### 1. Student Management System (Pure Aayu)
This repository contains a fully functional **Student Management System** built entirely in **Pure Aayu** to demonstrate the language's core capabilities, including data manipulation and file persistence.

**Features Implemented:**
- `Student` entity record definition.
- Full CRUD operations (Add, View, Update, Delete) on student records.
- Seamless File I/O for saving and loading the database from text files.
- Loops, conditionals, and structured data handling.

#### Example: `Student` Record Definition
```aayu
record Student.
    id
    name
    age
end.
```

#### Example: Adding a Student in `main.aayu`
```aayu
task add_student with id and name and age.
    Student s is.
        id id
        name name
        age age
    end.
    list temp is.
        s
    end.
    db is db + temp.
    show "=> Added Student: " + name.
end.

run add_student with "101" and "Aman" and "20".
```

---

## 🚀 Running the Project

Ensure you have Python installed to run the Aayu interpreter.

```bash
python run.py main.aayu
```

**Expected Output:**
```text
====================================
   AAYU STUDENT MANAGEMENT SYSTEM   
====================================

[1] Adding Students...
=> Added Student: Aman
=> Added Student: Rohit
=> Added Student: Sneha

[2] Displaying all students...
--- Student Database ---
ID: 101 | Name: Aman | Age: 20
ID: 102 | Name: Rohit | Age: 22
ID: 103 | Name: Sneha | Age: 21
------------------------
```

---

## 🛠️ Future Roadmap (Phase 2)

Aayu is rapidly evolving! The next steps for the language include:
1. **Building more Real-World Projects:**
   - E-Commerce Backend Demo
   - Task Manager
   - Mini Web Backend
2. **Aayu Specification v1.0:** Freezing the syntax and features.
3. **VS Code Extension:** Adding official syntax highlighting and IntelliSense for `.aayu` files.
4. **GitHub Linguist PR:** Registering Aayu as an official GitHub language!
