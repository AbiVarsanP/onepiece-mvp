import streamlit as st
from io import StringIO
import sys
from contextlib import redirect_stdout
from onepiece_interpreter import run_string

st.set_page_config(page_title="OnePiece Language Playground", layout="wide")

st.title("OnePiece Language Playground")
st.markdown("Write, run, and explore the OnePiece programming language, inspired by the Straw Hat Pirates!")

# --- Sidebar ---
st.sidebar.header("OnePiece Playground")
mode = st.sidebar.selectbox("Select Mode", ["Playground", "Examples", "Documentation"])
st.sidebar.markdown("A fun language with pirate-themed syntax. Run `onepiece script.op` or use this playground to test your code!")

# --- Example code snippets ---
examples = {
    "Variables & Print": '''
let a = 5
let b = 3.14
let c = "Hello"
let d = [1, 2, 3]

Usopp.shoot("Integer:", a)
Usopp.shoot("Float:", b)
Usopp.shoot("String:", c)
Usopp.shoot("List:", d)
''',

    "Loops & Conditionals": '''
let x = 1
Usopp.shoot("Initial x:", x)
x = x + 1
Usopp.shoot("Reassigned x:", x)

let i = 0
Luffy.stretch(3):
    Usopp.shoot("Luffy iteration:", i)
    i = i + 1

let fruits = ["apple", "banana"]
Robin.clone(fruits, 2):
    Usopp.shoot("Cloned fruits:", clones)

let j = 0
while j < 2:
    Usopp.shoot("While loop:", j)
    j = j + 1

Nami.navigate(x > 1):
    Usopp.shoot("Nami says: x is greater than 1")
else:
    Usopp.shoot("Nami says: x is not greater than 1")
''',

    "Functions & Ships": '''
ship StrawHat:
    fn greet(name):
        Usopp.shoot("Greeting from StrawHat:", name)
        return "Welcome, " + name
    let crew = ["Luffy", "Zoro", "Nami"]

let greeting = sail StrawHat.greet("Sanji")
Usopp.shoot("Sail result:", greeting)

fn add(a, b):
    return a + b

let sum = add(2, 3)
Usopp.shoot("Sum:", sum)
''',

    "Built-in Crew Helpers": '''
let x = 3.14
Usopp.shoot("Original:", x)
let n = Chopper.heal(x, "Int")
Usopp.shoot("Chopper healed :", n)

let ship_obj = Franky.build("Ship", "name=Sunny", "cannons=12")
Usopp.shoot("Built ship:", ship_obj)

let arr = [1, 2, 3, 4, 5]
let s = Zoro.slice(arr, 1, 4)
Usopp.shoot("Sliced:", s)

let dish = Sanji.cook("soup", ["tomato", "onion"])
Usopp.shoot("Sanji's dish:", dish)

let crew_list = Jinbe.stream(["Luffy", "Zoro", "Nami"])
for member in crew_list:
    Usopp.shoot("Crew member:", member)
''',

    "Comprehensive Example": '''
ship StrawHat:
    fn greet(name):
        Usopp.shoot("Greeting from StrawHat:", name)
        return "Welcome, " + name
    let crew = ["Luffy", "Zoro", "Nami"]

let x = 1
Usopp.shoot("Initial x:", x)
x = x + 1
Usopp.shoot("Reassigned x:", x)

let i = 0
Luffy.stretch(3):
    Usopp.shoot("Luffy iteration:", i)
    i = i + 1

let fruits = ["apple", "banana"]
Robin.clone(fruits, 2):
    Usopp.shoot("Cloned fruits:", clones)

let j = 0
while j < 2:
    Usopp.shoot("While loop:", j)
    j = j + 1

let sliced = Zoro.slice(fruits, 0, 1)
Usopp.shoot("Sliced fruits:", sliced)

Nami.navigate(x > 1):
    Usopp.shoot("Nami says: x is greater than 1")
else:
    Usopp.shoot("Nami says: x is not greater than 1")

let dish = Sanji.cook("soup", ["tomato", "onion"])
Usopp.shoot("Sanji's dish:", dish)

let greeting = sail StrawHat.greet("Sanji")
Usopp.shoot("Sail result:", greeting)

let healed = Chopper.heal(42.5, "Int")
Usopp.shoot("Healed value:", healed)

let ship = Franky.build("Sunny", "color=blue", "size=large")
Usopp.shoot("Franky's ship:", ship)

let crew_list = Jinbe.stream(["Luffy", "Zoro", "Nami"])
for member in crew_list:
    Usopp.shoot("Crew member:", member)
'''
}

# --- Mode: Playground ---
if mode == "Playground":
    st.subheader("Write your OnePiece code here:")
    st.markdown("Enter your code below and click **Run Code** to see the output. Try the examples from the 'Examples' mode for inspiration!")
    code = st.text_area("Your Code", value=examples["Variables & Print"], height=400, placeholder="e.g., let x = 5\nUsopp.shoot('Value:', x)")
    if st.button("Run Code"):
        f = StringIO()
        try:
            with redirect_stdout(f):
                run_string(code)
            output = f.getvalue()
            st.subheader("Output")
            if output:
                st.text(output)
            else:
                st.info("Code executed successfully, but produced no output.")
        except Exception as e:
            st.error(f"Runtime Error: {e}")

# --- Mode: Examples ---
elif mode == "Examples":
    st.subheader("Example OnePiece Programs")
    st.markdown("Select an example to view and run. Each showcases different language features.")
    ex = st.selectbox("Select Example", list(examples.keys()))
    st.code(examples[ex], language="text")
    if st.button("Run Example"):
        f = StringIO()
        try:
            with redirect_stdout(f):
                run_string(examples[ex])
            output = f.getvalue()
            st.subheader("Output")
            if output:
                st.text(output)
            else:
                st.info("Example executed successfully, but produced no output.")
        except Exception as e:
            st.error(f"Runtime Error: {e}")

# --- Mode: Documentation ---
elif mode == "Documentation":
    st.subheader("OnePiece Language Features")
    st.markdown("""
The OnePiece Language is a fun, pirate-themed programming language inspired by the Straw Hat Pirates from One Piece. Below are its core features.

### Variables
- **Syntax**: `let x = value`
- **Types**: Supports `Int`, `Float`, `String`, `List`
- **Reassignment**: Use `x = x + 1` for reassignment without `let`
- **Example**:
  ```text
  let x = 5
  Usopp.shoot("Value:", x)
  x = x + 1
  Usopp.shoot("Reassigned:", x)
  ```

### Printing
- **Syntax**: `Usopp.shoot(arg1, arg2, ...)`
- **Description**: Prints arguments with a `[Usopp 🎯]` prefix
- **Example**:
  ```text
  Usopp.shoot("Hello, Luffy!")
  ```

### Loops
- **Luffy.stretch(N)**: Repeats the block N times
  ```text
  Luffy.stretch(3):
      Usopp.shoot("Loop!")
  ```
- **Robin.clone(value, N)**: Creates N copies of a value, accessible as `clones` in the block
  ```text
  Robin.clone(["apple"], 2):
      Usopp.shoot("Clones:", clones)
  ```
- **for var in list**: Iterates over a list or stream
  ```text
  for x in [1, 2, 3]:
      Usopp.shoot("Value:", x)
  ```
- **while condition**: Loops while the condition is true
  ```text
  let i = 0
  while i < 3:
      Usopp.shoot("While:", i)
      i = i + 1
  ```

### Conditionals
- **Nami.navigate(condition)**: Executes a block if the condition is true, with optional `else`
  ```text
  Nami.navigate(x > 1):
      Usopp.shoot("True!")
  else:
      Usopp.shoot("False!")
  ```

### Functions
- **Syntax**: `fn name(params): ...`
- **Return**: `return value`
- **Example**:
  ```text
  fn add(a, b):
      return a + b
  let sum = add(2, 3)
  Usopp.shoot("Sum:", sum)
  ```

### Ships
- **Syntax**: `ship Name: ...`
- **Description**: Defines a module/namespace for functions and variables
- **Call**: `sail Ship.fn_name(args)`
- **Example**:
  ```text
  ship Sunny:
      fn greet(name):
          Usopp.shoot("Ahoy,", name)
  sail Sunny.greet("Luffy")
  ```

### Crew Helpers
| Helper | Description | Example |
|--------|-------------|---------|
| Chopper.heal(value, Type) | Converts value to specified type (Int, Float, String) | `let n = Chopper.heal(3.14, "Int")` |
| Franky.build(type, 'k=v') | Builds a structure with type and key-value properties | `let ship = Franky.build("Ship", "name=Sunny", "cannons=12")` |
| Zoro.slice(list, start, end) | Slices a list or string from start to end | `let s = Zoro.slice([1,2,3], 0, 2)` |
| Nami.navigate(condition): ... else: ... | Conditional execution based on condition | `Nami.navigate(x > 1): Usopp.shoot("True")` |
| Jinbe.stream(list_or_string) | Creates an iterator from a list or comma-separated string | `for m in Jinbe.stream(["Luffy", "Zoro"]): ...` |
| Sanji.cook(dish_name, ingredients) | Creates a dish with name and ingredient list | `let dish = Sanji.cook("soup", ["tomato", "onion"])` |

### Notes
- Use `+` for numeric addition (e.g., `x + 1`) or string concatenation.
- Conditions support `==`, `!=`, `<`, `<=`, `>`, `>=`.
- Indentation is 4 spaces.
""")