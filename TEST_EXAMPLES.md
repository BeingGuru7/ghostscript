# Multi-Language Conversion Test Examples

## Test 1: Python → Java
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

print(factorial(5))
```

## Test 2: JavaScript → Python
```javascript
function greet(name) {
    console.log("Hello, " + name);
}

const numbers = [1, 2, 3, 4, 5];
const doubled = numbers.map(x => x * 2);
console.log(doubled);
```

## Test 3: Python → Go
```python
def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_list([10, 20, 30]))
```

## Test 4: Java → C#
```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello World");
        int x = 42;
    }
}
```

## Test 5: Ruby → JavaScript
```ruby
def calculate_average(numbers)
  sum = numbers.sum
  sum.to_f / numbers.length
end

puts calculate_average([1, 2, 3, 4, 5])
```

## Test 6: C++ → Python
```cpp
#include <iostream>
using namespace std;

int main() {
    cout << "Hello from C++" << endl;
    int result = 10 + 20;
    return 0;
}
```

## Test 7: PHP → Java
```php
<?php
function add($a, $b) {
    return $a + $b;
}

echo add(5, 10);
?>
```

## Test 8: Python → C++
```python
def is_even(n):
    return n % 2 == 0

print(is_even(42))
print(is_even(17))
```

## Quick Test Instructions

1. Open http://localhost:3000
2. Login with: demo@ghostscript.com / demo123
3. Copy any code example above
4. Select source language from dropdown
5. Select target language from "Convert to:" dropdown
6. Click 🔄 Convert
7. See the magic! ✨

## Expected Features

- ✅ Automatic syntax conversion
- ✅ Print statement translation
- ✅ Function/method conversion
- ✅ Proper indentation/braces
- ✅ Type inference where possible
- ✅ Language-specific boilerplate
- ✅ Import/include statements
- ✅ Test case generation
