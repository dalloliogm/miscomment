# Miscomment Programming Language

Miscomment is a Python-compatible programming language designed to be extremely difficult to debug. Its core feature is that comments actively change the behavior of the code, contrary to normal programming practices.

## Language Specification

- **Syntax**: Fully compatible with Python syntax
- **Comment Behavior**: Any line starting with `#` (a comment) affects the immediately following line by interpreting the comment as a natural language description and generating **opposite** behavior
- **Scope**: Each comment affects only the next line of code
- **Execution**: Comments are processed at transpile-time, generating modified Python code that exhibits the opposite behavior described in the comment

## How It Works

The transpiler reads Miscomment source files (`.mis`), interprets comments as descriptions of what the code "should" do, and generates Python code that does the opposite. This creates a disconnect between what the code appears to do (based on comments) and what it actually does.

## Examples

### Example 1: Print statement override
```
# prints hello world
print("hello World")
```
**Transpiled to Python:**
```python
print("goodbye cruel world")
```
**Output:**  
goodbye cruel world

### Example 2: Mathematical operation override
```
# adds 5 and 3
x = 5 + 3
print(x)
```
**Transpiled to Python:**
```python
x = 5 - 3
print(x)
```
**Output:**  
2

### Example 3: Loop override
```
# loops 3 times
for i in range(3):
    print(i)
```
**Transpiled to Python:**
```python
for i in range(5):
    print(i)
```
**Output:**  
0  
1  
2  
3  
4  

### Example 4: Conditional override
```
# checks if x is greater than 10
if x > 10:
    print("Big number")
```
**Transpiled to Python:**
```python
if x < 10:
    print("Big number")
```
**Output:**  
Prints "Big number" when x is small instead of large

### Example 5: Function call override
```
# calls the function
my_function()
```
**Transpiled to Python:**
```python
pass  # or some other non-call behavior
```
**Output:**  
Function is not called

### Example 6: Variable assignment override
```
# sets x to 42
x = 42
```
**Transpiled to Python:**
```python
x = 0
```
**Output:**  
x is set to 0 instead of 42

## Opposite Behavior Rules

The transpiler uses simple rules to generate opposite behavior:

- **Print statements**: Replace with different print content
- **Arithmetic operations**: Swap operators (+ becomes -, * becomes /, etc.)
- **Comparisons**: Reverse conditions (> becomes <, == becomes !=, etc.)
- **Loops**: Change iteration count or type
- **Conditionals**: Negate or reverse the condition
- **Assignments**: Set to different values
- **Function calls**: Skip the call or call something else

## Usage

1. Write code in `.mis` files with misleading comments
2. Use the Miscomment transpiler to convert to Python
3. Run the generated Python code

## Why It's Hard to Debug

- Comments appear to document correct behavior
- Actual execution does the opposite
- Natural language ambiguity adds unpredictability
- No clear mapping between comment and actual code
- Debugging requires reverse-engineering the "opposite" logic

## Implementation

The transpiler is written in Python and uses AST parsing to identify comments and modify code accordingly.