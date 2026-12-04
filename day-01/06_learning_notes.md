# Day 1 — Python Fundamentals

**Learning Goal:** Understand how Python stores information, receives user input, displays output, and converts data between different types.

---

## 1. Introduction to Python

Python is a high-level, general-purpose programming language known for its readable syntax and versatility.

It is used in:
- Web development
- Artificial Intelligence (AI)
- Machine Learning (ML)
- Data Science
- Automation
- Software development

### First Python Program

```python
print("Hello World")
```

**Output:**
```text
Hello World
```

---

## 2. The `print()` Function

### What is it?

`print()` is a built-in Python function used to display information on the screen.

### Syntax

```python
print(value)
```

### Examples

```python
print("Hello World")
print(100)
print(10 + 20)
```

**Output:**
```text
Hello World
100
30
```

### Important points

- Text must be enclosed in quotation marks.
- Numbers can be printed without quotation marks.
- Python evaluates mathematical expressions inside `print()`.

---

## 3. Variables

### What is a variable?

A variable is a name that refers to a value stored in a program. It allows us to reuse and manipulate that value without entering it repeatedly.

Think of a variable as a labelled container that holds information.

### Syntax

```python
variable_name = value
```

### Example

```python
name = "Pritam"
age = 31
city = "Agartala"

print(name)
print(age)
print(city)
```

**Output:**
```text
Pritam
31
Agartala
```

### Variable assignment

The `=` symbol is called the assignment operator.

It assigns a value to a variable.

For example:

```python
age = 31
```

This assigns the value `31` to the variable `age`.

### Rules for naming variables

1. A variable name can contain letters, numbers and underscores.
2. It cannot begin with a number.
3. Spaces are not allowed.
4. Python is case-sensitive.
5. Avoid using Python reserved keywords as variable names.

### Naming convention

Python commonly uses `snake_case`.

```python
customer_name = "Rahul"
product_price = 500
total_bill = 1500
```

---

## 4. Python Data Types

### What are data types?

A data type defines the kind of value a variable holds.

Python has several built-in data types.

### Four basic data types

| Data type | Meaning | Example |
|---|---|---|
| `str` | String (text) | `"Python"` |
| `int` | Integer (whole number) | `31` |
| `float` | Decimal number | `5.9` |
| `bool` | Boolean (True/False) | `True` |

### Examples

```python
name = "Pritam"
age = 31
height = 5.9
learning_python = True

print(type(name))
print(type(age))
print(type(height))
print(type(learning_python))
```

**Output:**
```text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

### The `type()` Function

`type()` tells us the data type of a value or variable.

```python
number = 100

print(type(number))
```

**Output:**
```text
<class 'int'>
```

### Important distinction: Integer vs String

```python
a = 31
b = "31"

print(type(a))
print(type(b))
```

**Output:**
```text
<class 'int'>
<class 'str'>
```

Although both contain the characters `31`, their data types are different.

- `31` is an integer.
- `"31"` is a string.

Quotation marks make the difference.

---

## 5. Strings and String Concatenation

### What is a string?

A string is a sequence of characters used to represent text.

Strings are written inside single or double quotation marks.

```python
name = "Pritam"
city = 'Agartala'
```

Both single and double quotation marks can be used to create strings.

### String concatenation

String concatenation means joining two or more strings together using the `+` operator.

### Example

```python
first_name = "Pritam"
last_name = "Saha"

full_name = first_name + last_name

print(full_name)
```

**Output:**
```text
PritamSaha
```

To include a space:

```python
full_name = first_name + " " + last_name

print(full_name)
```

**Output:**
```text
Pritam Saha
```

### Important: String concatenation vs addition

```python
a = "10"
b = "20"

print(a + b)
```

**Output:**
```text
1020
```

Why?

Because both values are strings. Python joins them instead of performing mathematical addition.

Compare this with:

```python
a = 10
b = 20

print(a + b)
```

**Output:**
```text
30
```

**My understanding:** The `+` operator can perform numerical addition or string concatenation depending on the data types of the values.

---

## 6. The `input()` Function

### What is it?

`input()` is a built-in Python function that allows a program to receive information from the user while the program is running.

It makes programs interactive.

### Syntax

```python
variable = input("Question or instruction: ")
```

### Example

```python
name = input("What's your name? ")

print("Hello", name)
```

**Example output:**
```text
What's your name? Rahul
Hello Rahul
```

### How does it work?

1. Python displays the message inside `input()`.
2. The program waits for the user to enter something.
3. The user enters a value.
4. Python returns the entered value.
5. The value is assigned to the variable.

### Very important rule

`input()` always returns a string (`str`), even when the user enters a number.

Example:

```python
age = input("Enter your age: ")

print(type(age))
```

If the user enters `31`, the output is:

```text
<class 'str'>
```

The entered value is stored as `"31"`, not `31`.

---

## 7. Type Conversion (Type Casting)

### What is type conversion?

Type conversion means converting a value from one data type into another.

It is especially useful when working with user input because `input()` returns strings.

### Four important conversion functions

| Function | Purpose | Example | Result |
|---|---|---|---|
| `int()` | Convert into integer | `int("25")` | `25` |
| `float()` | Convert into float | `float("25.5")` | `25.5` |
| `str()` | Convert into string | `str(25)` | `"25"` |
| `bool()` | Convert into boolean | `bool(1)` | `True` |

### A. `int()`

Converts a suitable value into an integer.

```python
age = "31"

converted_age = int(age)

print(converted_age)
print(type(converted_age))
```

**Output:**
```text
31
<class 'int'>
```

### B. `float()`

Converts a suitable value into a decimal number.

```python
price = "99.50"

converted_price = float(price)

print(converted_price)
print(type(converted_price))
```

**Output:**
```text
99.5
<class 'float'>
```

### C. `str()`

Converts a value into a string.

```python
age = 31

message = "My age is " + str(age)

print(message)
```

**Output:**
```text
My age is 31
```

### D. `bool()`

Converts a value into `True` or `False`.

```python
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Python"))
```

**Output:**
```text
True
False
False
True
```

Important rules:
- Zero converts to `False`.
- Empty strings convert to `False`.
- Non-zero numbers convert to `True`.
- Non-empty strings convert to `True`.

Even `"False"` becomes `True` because it is a non-empty string.

### Type conversion with `input()`

Instead of writing:

```python
age = input("Enter your age: ")
age = int(age)
```

We can write:

```python
age = int(input("Enter your age: "))
```

This converts the entered value into an integer immediately.

For decimal input:

```python
price = float(input("Enter product price: "))
```

---

## 8. Common Errors and Mistakes

### Mistake 1: Adding strings instead of numbers

```python
a = "10"
b = "20"

print(a + b)
```

Output: `1020`

**Reason:** Both values are strings.

**Correction:**

```python
print(int(a) + int(b))
```

Output: `30`

### Mistake 2: Mixing strings and integers

```python
age = 31

print("My age is " + age)
```

This produces a `TypeError`.

**Correction:**

```python
print("My age is " + str(age))
```

### Mistake 3: Converting invalid text into an integer

```python
age = int("thirty")
```

This produces a `ValueError`.

**Reason:** Python cannot interpret the word `"thirty"` as an integer.

### Mistake 4: Converting a decimal string directly into an integer

```python
price = int("99.50")
```

This produces a `ValueError`.

**Correction:**

```python
price = float("99.50")
```

---

## 9. Practical Program — Shopping Bill Calculator

### Objective

Create a program that:
- Asks for the customer's name.
- Collects the prices of six products.
- Converts the prices into integers.
- Calculates the total bill.
- Displays the customer's name and total amount.

### Code

```python
name = input("What's your name: ")

num1 = int(input("Enter first product price: "))
num2 = int(input("Enter second product price: "))
num3 = int(input("Enter third product price: "))
num4 = int(input("Enter fourth product price: "))
num5 = int(input("Enter fifth product price: "))
num6 = int(input("Enter sixth product price: "))

total = num1 + num2 + num3 + num4 + num5 + num6

print("Hello", name)
print("Your total bill amount is:", total)
```

### Concepts used

- Variables
- `input()`
- `int()`
- `print()`
- Integer addition

### Improvement learned

Instead of converting the values during calculation, we can convert them when collecting input.

This makes the code cleaner and avoids repeated conversion.

---

## 10. Day 1 Key Takeaways

1. Variables allow us to store and reuse values.
2. Data types define the kind of information a variable holds.
3. `print()` displays information.
4. `input()` receives information from the user.
5. `input()` always returns a string.
6. String concatenation joins strings together.
7. `int()`, `float()`, `str()` and `bool()` perform type conversion.
8. The same operator can behave differently depending on data types.
9. Understanding data types is essential for performing correct operations.

---

## 11. My Revision Questions

Try answering these without looking at the notes.

1. What is a variable?
2. What is the difference between `31` and `"31"`?
3. What does `type()` do?
4. What is the purpose of `print()`?
5. What is the purpose of `input()`?
6. Why does `input()` return a string?
7. What is string concatenation?
8. What is the difference between `int()` and `float()`?
9. Why does `"10" + "20"` produce `"1020"`?
10. What error occurs when we try `int("hello")`?

---

**Day 1 Status:** Python fundamentals — introductory concepts covered.