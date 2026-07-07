# DSA Patterns Library

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Data Structures](https://img.shields.io/badge/Concepts-Data%20Structures-orange?style=for-the-badge)
![Algorithms](https://img.shields.io/badge/Concepts-Algorithms-red?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue.svg)

## Overview

The DSA Patterns Library is a meticulously crafted collection of clean, idiomatic Python implementations for the most common algorithmic interview patterns. Each pattern—including Two Pointers, Sliding Window, and Graph Traversal (BFS/DFS)—is presented with clarity, focusing on readability and correctness, and is accompanied by comprehensive unit tests to ensure reliability and facilitate understanding. This project serves as a robust resource for students and professionals looking to solidify their understanding of fundamental algorithms and prepare for technical interviews.

## Features

*   **Core Algorithmic Patterns:** Clean Python implementations of essential patterns like Two Pointers, Sliding Window, and Graph Traversal (BFS/DFS).
*   **Readability & Maintainability:** Code designed for maximum clarity, following Python best practices and conventions.
*   **Comprehensive Unit Tests:** Each pattern implementation is thoroughly tested using `pytest` to validate correctness across various edge cases and scenarios.
*   **Educational Resource:** An ideal learning tool to understand the application and nuances of common algorithmic techniques.
*   **Interview Preparation:** A practical repository to review and practice foundational algorithms frequently encountered in technical interviews.

## Tech Stack

| Category            | Technology           | Description                                  |
| :------------------ | :------------------- | :------------------------------------------- |
| **Programming**     | Python               | Primary language for all implementations.    |
| **Core Concepts**   | Data Structures      | Foundations for efficient data organization. |
| **Core Concepts**   | Algorithms           | Logic for solving computational problems.    |
| **Testing Framework** | Pytest               | For writing and running robust unit tests.   |

## Installation

To get a local copy up and running, follow these simple steps.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/dsa-patterns-library.git
    cd dsa-patterns-library
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Running Tests

To verify the correctness of all implemented patterns, navigate to the project root and run `pytest`:

```bash
pytest

### Importing and Using Patterns

You can import and use the functions from `dsa-patterns-library` in your own Python scripts.

**Example: Using Two Pointers**

```python
# From your_script.py
from patterns.two_pointers import sum_of_two_pointers

# Example usage (assuming sum_of_two_pointers takes a list and a target)
nums = [1, 2, 3, 4, 5]
target = 7
result = sum_of_two_pointers(nums, target)
print(f"Two Pointers result for target {target}: {result}")
# Expected output might be [2, 5] or indices depending on implementation
```

## Project Structure

```
.
├── patterns/
│   ├── graph_traversal.py
│   ├── sliding_window.py
│   └── two_pointers.py
├── tests/
│   └── test_patterns.py
├── requirements.txt
└── README.md

## Interview Q&A

### 1. What motivated you to create this DSA Patterns Library, and what did you learn in the process?

I created this library to deepen my understanding of core algorithmic patterns and to build a robust, personal reference that adheres to best practices in Python. While many resources explain these patterns, I wanted to consolidate them into a consistently styled, well-tested codebase. This project reinforced my understanding of various data structures and their optimal use, significantly improved my ability to design clear function interfaces, and honed my skills in writing comprehensive unit tests. It also highlighted the importance of clean code and documentation for maintainability and collaboration.

### 2. How do you ensure the correctness and efficiency of your pattern implementations?

Ensuring correctness and efficiency is paramount. I approach this in several ways:
1.  **Unit Testing:** Every function has a dedicated suite of unit tests using `pytest`, covering positive cases, edge cases (e.g., empty inputs, single-element inputs, duplicates, boundary conditions), and various constraint violations where applicable.
2.  **Algorithm Analysis:** Before implementation, I analyze the time and space complexity of the chosen algorithm to ensure it meets optimal performance characteristics. Post-implementation, I review the code to confirm it aligns with the analyzed complexity.
3.  **Code Review & Self-Correction:** I regularly review my own code for potential logic errors, off-by-one errors, or inefficiencies, often cross-referencing with trusted algorithmic resources.
4.  **Clarity & Simplicity:** I prioritize clear, simple code, as complex code is more prone to bugs. This often involves breaking down problems into smaller, manageable functions.

### 3. How does your DSA Patterns Library stand out from other available resources or standard library implementations?

This library distinguishes itself through its specific focus on *interview patterns* rather than a general collection of algorithms. While Python's standard library offers robust data structures, it doesn't explicitly provide idiomatic implementations of common algorithmic *patterns*. My library focuses on:
*   **Pedagogical Clarity:** The code is designed to be easily understandable for those learning or reviewing these patterns, prioritizing readability over ultra-concise "golfed" solutions.
*   **Consistency:** All implementations follow a consistent Pythonic style, making it easier to navigate and learn across different patterns.
*   **Dedicated Test Coverage:** Each pattern comes with a strong set of unit tests, which not only validate the implementation but also serve as practical examples of how the patterns behave with different inputs.
*   **Direct Application:** It's built from the perspective of a developer preparing for interviews, addressing the specific problem-solving approaches commonly tested.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
