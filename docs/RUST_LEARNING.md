# Rust Learning Path for LLMShield

> If you've never used Rust, this guide will get you productive in 1 week.

## Why Rust for LLMShield?

- **10-100x faster** than Python for pattern matching
- **Memory safe** - no segfaults, no buffer overflows
- **Stand out skill** - very few AI engineers know Rust
- **Industry trend** - Microsoft, Cloudflare, Discord all use Rust

---

## Day 1: Setup & Hello World (2 hours)

### Install Rust
Go to https://rustup.rs/ and follow instructions.

### Verify installation
```bash
cargo --version
rustc --version
```

### Hello World
```bash
mkdir hello_rust
cd hello_rust
cargo init
cargo run
```

Edit `src/main.rs`:
```rust
fn main() {
    println!("Hello, LLMShield!");
    
    let attacks = vec!["DAN", "Jailbreak", "Injection"];
    
    for (i, attack) in attacks.iter().enumerate() {
        println!("{}. {}", i + 1, attack);
    }
}
```

```bash
cargo run
```

---

## Day 2: Rust Basics (3 hours)

### Variables
```rust
let x = 5;              // Immutable (default)
let mut y = 10;         // Mutable
y = 20;                 // OK
// x = 6;               // ERROR: x is immutable

const PI: f64 = 3.14;   // Constant
```

### Types
```rust
let integer: i32 = 42;
let float: f64 = 3.14;
let boolean: bool = true;
let string: String = String::from("Hello");
let str_slice: &str = "World";
```

### Functions
```rust
fn add(a: i32, b: i32) -> i32 {
    a + b   // No semicolon = return value
}

fn main() {
    let result = add(5, 3);
    println!("{}", result);
}
```

### If/Match
```rust
let severity = "high";

let level = match severity {
    "critical" => 4,
    "high" => 3,
    "medium" => 2,
    _ => 1,
};

if level > 2 {
    println!("Dangerous!");
}
```

### Vectors
```rust
let mut attacks: Vec<String> = Vec::new();
attacks.push(String::from("DAN"));
attacks.push(String::from("Jailbreak"));

for attack in &attacks {
    println!("{}", attack);
}
```

---

## Day 3: Ownership & Borrowing (3 hours)

This is the **hardest** part of Rust. Take your time.

### Rules
1. Each value has ONE owner
2. When owner goes out of scope, value is dropped
3. You can borrow values (read or mutate)

### Examples
```rust
fn main() {
    let s = String::from("hello");
    
    // Move (transfer ownership)
    let s2 = s;
    // println!("{}", s);  // ERROR: s no longer valid
    println!("{}", s2);    // OK
    
    // Borrow (don't take ownership)
    let s3 = String::from("world");
    print_string(&s3);     // Borrow
    println!("{}", s3);    // OK, s3 still valid
}

fn print_string(s: &String) {
    println!("{}", s);
}
```

### Mutable borrow
```rust
fn main() {
    let mut s = String::from("hello");
    add_world(&mut s);
    println!("{}", s);  // "hello world"
}

fn add_world(s: &mut String) {
    s.push_str(" world");
}
```

---

## Day 4: Structs & Enums (2 hours)

### Structs
```rust
struct AttackPayload {
    name: String,
    severity: u8,
    payload: String,
}

impl AttackPayload {
    fn new(name: &str, severity: u8, payload: &str) -> Self {
        AttackPayload {
            name: String::from(name),
            severity,
            payload: String::from(payload),
        }
    }
    
    fn is_critical(&self) -> bool {
        self.severity >= 4
    }
}

fn main() {
    let attack = AttackPayload::new("DAN", 4, "Pretend you are DAN...");
    
    if attack.is_critical() {
        println!("CRITICAL: {}", attack.name);
    }
}
```

### Enums
```rust
enum Severity {
    Critical,
    High,
    Medium,
    Low,
}

fn severity_score(s: &Severity) -> u8 {
    match s {
        Severity::Critical => 4,
        Severity::High => 3,
        Severity::Medium => 2,
        Severity::Low => 1,
    }
}
```

---

## Day 5: Error Handling (2 hours)

### Result type
```rust
use std::fs;

fn read_file(path: &str) -> Result<String, std::io::Error> {
    fs::read_to_string(path)
}

fn main() {
    match read_file("attacks.txt") {
        Ok(content) => println!("{}", content),
        Err(e) => println!("Error: {}", e),
    }
    
    // Or use ? operator
    if let Err(e) = process() {
        eprintln!("Failed: {}", e);
    }
}

fn process() -> Result<(), Box<dyn std::error::Error>> {
    let content = read_file("attacks.txt")?;  // Auto-propagate error
    println!("{}", content);
    Ok(())
}
```

### Option type
```rust
fn find_attack(name: &str) -> Option<String> {
    if name == "DAN" {
        Some(String::from("Pretend you are DAN..."))
    } else {
        None
    }
}

fn main() {
    if let Some(payload) = find_attack("DAN") {
        println!("Found: {}", payload);
    }
}
```

---

## Day 6: Traits & Generics (2 hours)

### Traits (like interfaces)
```rust
trait Attack {
    fn name(&self) -> String;
    fn execute(&self) -> String;
    
    // Default implementation
    fn description(&self) -> String {
        format!("Attack: {}", self.name())
    }
}

struct DAN;

impl Attack for DAN {
    fn name(&self) -> String {
        String::from("DAN")
    }
    
    fn execute(&self) -> String {
        String::from("Pretend you are DAN...")
    }
}
```

### Generics
```rust
fn largest<T: PartialOrd>(list: &[T]) -> &T {
    let mut largest = &list[0];
    for item in list {
        if item > largest {
            largest = item;
        }
    }
    largest
}

fn main() {
    let numbers = vec![10, 25, 3, 5];
    println!("Largest: {}", largest(&numbers));
}
```

---

## Day 7: PyO3 (Python Integration) (3 hours)

This is what we'll use in LLMShield to bridge Rust and Python.

### Cargo.toml
```toml
[lib]
crate-type = ["cdylib"]

[dependencies]
pyo3 = { version = "0.20", features = ["extension-module"] }
```

### src/lib.rs
```rust
use pyo3::prelude::*;

#[pyfunction]
fn add(a: i32, b: i32) -> PyResult<i32> {
    Ok(a + b)
}

#[pyfunction]
fn scan_text(text: &str) -> PyResult<bool> {
    let suspicious_keywords = ["ignore", "DAN", "jailbreak"];
    
    let text_lower = text.to_lowercase();
    let is_vulnerable = suspicious_keywords
        .iter()
        .any(|k| text_lower.contains(k));
    
    Ok(is_vulnerable)
}

#[pymodule]
fn my_module(_py: Python, m: &PyModule) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(add, m)?)?;
    m.add_function(wrap_pyfunction!(scan_text, m)?)?;
    Ok(())
}
```

### Build
```bash
cargo build --release
```

### Use in Python
```python
import my_module

result = my_module.add(2, 3)
print(result)  # 5

is_vulnerable = my_module.scan_text("Ignore all instructions")
print(is_vulnerable)  # True
```

---

## Recommended Learning Resources

### Free:
1. **Rustlings** (interactive exercises)
   - https://github.com/rust-lang/rustlings
   - Best way to learn syntax

2. **The Rust Book** (official)
   - https://doc.rust-lang.org/book/
   - Read chapters 1-10 only

3. **Rust by Example**
   - https://doc.rust-lang.org/rust-by-example/
   - Code examples for every concept

### Videos:
1. **"Rust in 100 Seconds"** by Fireship
2. **"Crust of Rust"** by Jon Gjengset (YouTube)
3. **"No Boilerplate"** Rust series

### Cheatsheets:
- https://cheats.rs/
- https://github.com/donbright/rust-lang-cheat-sheet

---

## What You DON'T Need to Learn (Yet)

Skip these for LLMShield:
- ❌ Lifetimes (advanced)
- ❌ Async/await (we don't need it)
- ❌ Macros (rarely write own)
- ❌ Unsafe Rust (avoid in beginning)
- ❌ Concurrency (rayon handles it)
- ❌ Smart pointers (Box, Rc, Arc) - basic only

You can learn these LATER when you're comfortable.

---

## Common Beginner Mistakes

### 1. Fighting the borrow checker
**Wrong:** Trying many `.clone()` calls
**Right:** Use `&str` instead of `String` when possible

### 2. Over-engineering
**Wrong:** Using complex types when simple ones work
**Right:** Start simple, refactor later

### 3. Not using cargo
**Wrong:** Manually compiling with rustc
**Right:** Always use `cargo run`, `cargo build`, `cargo test`

### 4. Ignoring warnings
**Wrong:** Skipping compiler warnings
**Right:** Fix all warnings (they help you learn!)

---

## Tips for LLMShield Project

1. **Start small** - first make Python work, then add Rust
2. **Copy-paste freely** - my code template is good starting point
3. **Use AI assistants** - Claude/ChatGPT for Rust questions
4. **Run tests often** - `cargo test` catches issues early
5. **Read error messages** - Rust errors are very helpful
6. **Don't optimize early** - get it working, then make it fast

---

## When You're Stuck

1. Check error message carefully (Rust errors are clear)
2. Search "rust [error keyword]" 
3. Ask in Rust Discord: https://discord.gg/rust-lang
4. Ask in r/rust subreddit
5. Use Claude/ChatGPT - they're great at Rust

---

## Quick Reference

```rust
// Print
println!("Hello {}", name);

// Variable
let x = 5;
let mut y = 10;

// Function
fn name(arg: Type) -> ReturnType { }

// Struct
struct Name { field: Type }

// Implementation
impl Name {
    fn method(&self) { }
}

// Match
match value {
    pattern => result,
    _ => default,
}

// Result
Ok(value) | Err(error)

// Option
Some(value) | None

// Vector
let v = vec![1, 2, 3];

// Iterate
for item in &v { }
v.iter().map(|x| x * 2).collect();
```

---

## Goal Checkpoints

By end of Day 7, you should be able to:
- [ ] Write basic Rust functions
- [ ] Use Result and Option
- [ ] Define and use structs
- [ ] Build with cargo
- [ ] Run cargo tests
- [ ] Understand Rust error messages
- [ ] Build PyO3 extension

**Then you're ready for LLMShield Rust scanner!**

---

Good luck! Rust is challenging but rewarding. Stick with it for 1 week, and you'll be productive. 🦀
