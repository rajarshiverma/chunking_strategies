# Code Chunking

Extract and parse code blocks from PDFs (supports Python, JavaScript, Java, C/C++).

## 📊 Sample Data

```
PDF Page with Python code:

"Here's how to implement a simple classifier:

```python
import numpy as np

def train_model(X, y):
    # Initialize parameters
    weights = np.zeros(X.shape[1])
    bias = 0

    # Training loop
    for epoch in range(100):
        predictions = np.dot(X, weights) + bias
        loss = calculate_loss(predictions, y)

    return weights, bias

class Classifier:
    def __init__(self, learning_rate=0.01):
        self.lr = learning_rate
        self.weights = None

    def fit(self, X, y):
        self.weights = np.random.randn(X.shape[1])
        # Training code here
        pass
```

This implementation uses gradient descent."
```

## 🔄 How It Chunks (AST Method - Python Only)

```python
chunks = code_chunker(text, method="ast", language="python", detect_code_blocks=True)
```

**Output:**
```
Chunk 1 (Function):
{
  "type": "function",
  "name": "train_model",
  "language": "python",
  "line_start": 4,
  "line_end": 13,
  "is_async": false,
  "code":
    "def train_model(X, y):
         # Initialize parameters
         weights = np.zeros(X.shape[1])
         bias = 0

         # Training loop
         for epoch in range(100):
             predictions = np.dot(X, weights) + bias
             loss = calculate_loss(predictions, y)

         return weights, bias",
  "imports": ["import numpy as np"]
}

Chunk 2 (Class):
{
  "type": "class",
  "name": "Classifier",
  "language": "python",
  "line_start": 15,
  "line_end": 22,
  "methods": ["__init__", "fit"],
  "code":
    "class Classifier:
         def __init__(self, learning_rate=0.01):
             self.lr = learning_rate
             self.weights = None

         def fit(self, X, y):
             self.weights = np.random.randn(X.shape[1])
             # Training code here
             pass"
}
```

## 🔄 Alternative: Regex Method (All Languages)

```python
chunks = code_chunker(javascript_code, method="functions", language="javascript")
```

**Sample JavaScript Input:**
```javascript
function processData(data) {
    return data.map(x => x * 2);
}

const calculate = (a, b) => {
    return a + b;
}
```

**Output:**
```
Chunk 1:
{
  "type": "code_block",
  "name": "processData",
  "language": "javascript",
  "code": "function processData(data) {...}"
}

Chunk 2:
{
  "type": "code_block",
  "name": "calculate",
  "language": "javascript",
  "code": "const calculate = (a, b) => {...}"
}
```

## 💡 Quick Usage

```python
from pypdf import PdfReader

reader = PdfReader("python_tutorial.pdf")
text = "".join(page.extract_text() for page in reader.pages)

# Extract Python code with AST
chunks = code_chunker(text, method="ast", language="python", detect_code_blocks=True)

# Process chunks
functions = [c for c in chunks if c['type'] == 'function']
classes = [c for c in chunks if c['type'] == 'class']

print(f"Found {len(functions)} functions and {len(classes)} classes")

for func in functions:
    print(f"Function: {func['name']}")
    print(f"Lines: {func['line_start']}-{func['line_end']}")
    print(func['code'])
```

## 🎯 Real Example

```
Input: Programming tutorial PDF (50 pages)

Output:
- 15 functions detected
- 5 classes detected
- 8 code blocks extracted

Function examples:
  • train_model (20 lines)
  • predict (8 lines)
  • evaluate_performance (15 lines)

Class examples:
  • NeuralNetwork (50 lines, 6 methods)
  • DataLoader (30 lines, 4 methods)
```

## ✅ Best For
- Programming tutorials
- Technical documentation
- Code examples in papers
- API documentation

## ❌ Not Ideal For
- Plain text (no code)
- Pseudocode
- Complex multi-file projects

## 🔧 Supported Languages

| Language | AST Support | Regex Support |
|----------|-------------|---------------|
| Python | ✅ Full | ✅ |
| JavaScript | ❌ | ✅ |
| Java | ❌ | ✅ |
| C/C++ | ❌ | ✅ |
