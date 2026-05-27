# Rules-Based Language Interpreter

## Overview

This project implements a small rules-based language inspired by compiler design principles.

The system performs:

1. Lexical analysis
2. Syntax analysis
3. Abstract Syntax Tree (AST) generation
4. Rule interpretation
5. Static analysis

The interpreter evaluates logical rules and derives new facts until reaching a fixed point.

---

# Project Structure

## lexer.py
Performs lexical analysis.
Converts source code into tokens.

## parser.py
Performs syntax analysis using a recursive descent parser.
Validates grammar rules and builds the AST.

## ast_nodes.py
Defines the AST node structures.

## interpreter.py
Executes rules and evaluates conditions.

## static_analysis.py
Detects:
- redundant rules
- conflicts
- potentially inactive rules

## main.py
Coordinates the execution pipeline.

---

# Language Grammar.

**Σ={rule, if, then, AND, :, >, <, =, id, value}.**

Program → RuleList

RuleList → Rule RuleList | ε

Rule → rule id : if Cond then Action

Cond → Cond AND Cond | Atom

Atom → id RelOp value | id

RelOp → > | < | =

Action → id

---

# Features.

- Rule-based execution.
- AND logical conditions.
- Variable comparisons.
- Fixed-point evaluation.
- Static analysis.

---

# Test Cases.
## Case 1.

Input:
```rule r1:
if temp > 30 then alert
```
state:
```
temp = 35
```
Output:

<img width="249" height="391" alt="image" src="https://github.com/user-attachments/assets/97c74053-2380-43be-ba30-03c7caa6d1e6" />

## Case 2.

Input:
```rule r1:
if temp > 30 then alert
rule r2:
if alert then fan_on
```
State:
```
temp = 35
```
Output:

<img width="342" height="547" alt="image" src="https://github.com/user-attachments/assets/892a3372-18ac-4a96-961c-cbaae4c92c83" />

.
.
.
etc

---

## Requirements.

- Python 3.8 or newer.
---

# How to Run.

``` bash
python main.py test_input.txt test_state.txt
```

- `test_input.txt`: contains rules in the specified syntax.
- `test_state.txt`: contains initial variable assignments and active facts.

If you omit the state file, the interpreter uses an empty initial state.

## Output.

- Activated facts are printed one per line in lexicographic order.
- If no facts are activated, the program prints exactly `(no output)`.
- Static analysis messages are printed after execution output.

## Authors.
- Nicolas Moreno Lopez.
- Ceyni Beltrán Hoyos.

## References.
- _[Aho - Compilers - Principles, Techniques, and Tools 2e.](https://theswissbay.ch/pdf/Gentoomen%20Library/Programming/Compiler/Aho%20-%20Compilers%20-%20Principles%2C%20Techniques%2C%20and%20Tools%202e.pdf)_
- _[Lenguajes formales y compiladores](https://docs.google.com/presentation/d/1ORUAyMeS7zoi3NWQOuiw5Hvum1zidWQFFRdCrrUIJz8/edit?usp=sharing) (Presentation_pages 419 to 428)._
- Fix errors: _[ChatGPT](https://chatgpt.com/)_.
