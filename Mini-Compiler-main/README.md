# Mini Compiler – Compiler Construction Project

## 📘 Overview
This project implements a **Mini Compiler** for a simple programming language as part of the **Compiler Construction** course at **DHA Suffa University**.

The purpose of this project is to demonstrate the **core phases of a compiler** in a simplified and educational manner, including lexical analysis, syntax analysis, semantic analysis, and intermediate code generation.

---

## 🎯 Project Objectives
- Understand the internal working of a compiler
- Implement major compiler phases using Python
- Apply compiler design concepts in a practical project
- Generate intermediate (Three Address) code for expressions

---

## 🧩 Compiler Phases Implemented

### 1. Lexical Analysis
- Converts source code into tokens
- Identifies keywords, identifiers, operators, and literals
- Reports illegal characters with line numbers

### 2. Syntax Analysis
- Validates grammar rules using a parser
- Constructs a parse tree
- Detects and reports syntax errors

### 3. Semantic Analysis
- Maintains a symbol table
- Checks variable declarations
- Detects semantic errors such as:
  - Undeclared variables
  - Duplicate declarations
  - Type mismatches

### 4. Intermediate Code Generation
- Generates **Three Address Code (TAC)**
- Breaks complex expressions into simpler instructions

---

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Compiler Tool:** PLY (Python Lex-Yacc)
- **IDE:** Visual Studio Code
- **Version Control:** Git & GitHub

---

## 📁 Project Structure

Mini-Compiler/
│
├── lexer.py # Lexical Analyzer
├── parser.py # Syntax Analyzer
├── main.py # Compiler Driver
├── requirements.txt # Required Python libraries
├── test_arithmetic.txt # Test case: arithmetic expressions
├── test_conditional.txt # Test case: if conditions
├── test_loop.txt # Test case: loops
├── test_error_type.txt # Test case: type error
├── test_error_undeclared.txt# Test case: undeclared variable
└── README.md


---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies
Make sure Python is installed, then run:
```bash 
pip install -r requirements.txt

python main.py test_arithmetic.txt


🧪 Testing

The project includes multiple test cases to validate:

Correct programs

Undeclared variables

Type mismatches

Conditional statements

Loop constructs

Each test demonstrates compiler error handling and correctness.



📊 Output

Token stream

Parse tree visualization

Symbol table

Three Address Code (TAC)

Semantic and syntax error messages (if any)


🚧 Limitations

Supports only integer data type

No real machine code generation

Limited grammar (educational purpose)


🔮 Future Enhancements

Support for arrays and functions

Code optimization techniques

Graphical User Interface (GUI)

Target machine code generation


👨‍🎓 Author

Ahmed Khan
BS Computer Science
DHA Suffa University
