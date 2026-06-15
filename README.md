# Aayu Student Management System 🎓

Welcome to the **Student Management System** built entirely using **Aayu** – a custom, easy-to-read programming language!

This project serves as a powerful demonstration of the capabilities of the Aayu language, showcasing custom data structures (records), lists, loops, conditionals, tasks (functions), and file I/O operations.

## ✨ Features

- **Add Student**: Add a new student record (ID, Name, Age).
- **Update Student**: Update details of an existing student using their ID.
- **Delete Student**: Remove a student record from the system.
- **Search Student**: Look up a student's information by their ID.
- **Save to File**: Serialize and save the entire student database to a persistent text file (`students.txt`).
- **Load from File**: Parse and load the database from a saved text file.

## 🚀 Getting Started

### Prerequisites

You need Python 3 installed on your machine to run the Aayu interpreter.

### Running the System

To run the Student Management System demo, simply use the `run.py` interpreter script with the `main.aayu` file:

```bash
python run.py main.aayu
```

## 🛠️ The Aayu Language

This project uses the Aayu custom programming language. Here is a glimpse of Aayu's syntax used in this project:

### Defining Records (Structures)
```aayu
record Student.
    id
    name
    age
end.
```

### Tasks (Functions) & Logic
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
```

## 📂 Project Structure

- `main.aayu`: The core application logic for the Student Management System written in Aayu.
- `lexer.py`: The lexical analyzer that breaks Aayu source code into tokens.
- `parser.py`: Parses tokens into an Abstract Syntax Tree (AST).
- `ast_nodes.py`: Defines the AST nodes for the Aayu language.
- `interpreter.py`: The engine that evaluates and executes the AST.
- `errors.py`: Custom error handling for Aayu runtime execution.
- `run.py`: The entry point for executing Aayu files.

---
*Created as a demonstration of the Aayu Programming Language.*
