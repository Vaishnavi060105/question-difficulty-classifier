# Question Difficulty Classifier

## Overview

The Question Difficulty Classifier is a Python-based assessment intelligence system that automatically categorizes assessment questions into three difficulty levels:

* Easy
* Medium
* Hard

The application analyzes question content using predefined classification rules and returns the appropriate difficulty label through a REST API. The project was developed using Python and Flask and includes input validation, edge-case handling, and API testing.

---

## Objective

The objective of this project is to automate the process of evaluating and labeling assessment questions based on their complexity. This helps educators, examination systems, and assessment platforms organize questions efficiently and maintain consistency in difficulty classification.

---

## Features

* Automatic difficulty classification
* Easy, Medium, and Hard labeling
* REST API implementation using Flask
* Input validation and error handling
* Ambiguous question handling
* Multi-topic question support
* JSON-based request and response processing
* API testing using Postman
* GitHub version control integration

---

## What I Implemented

### Difficulty Classification Engine

Developed a rule-based classification engine that analyzes question content and determines the appropriate difficulty level. The system uses keyword-based logic and complexity evaluation to classify questions as Easy, Medium, or Hard.

### Validation Module

Implemented input validation to ensure that only valid questions are processed. Invalid or empty inputs are detected and appropriate error responses are generated.

### REST API Development

Created a Flask-based API endpoint that accepts assessment questions through HTTP requests and returns classification results in JSON format.

### Edge Case Handling

Implemented logic to handle:

* Ambiguous questions
* Multi-topic questions
* Missing question inputs
* Invalid request formats

### Testing and Verification

Tested the application using Postman with multiple question types to verify classification accuracy and API functionality.

### Version Control

Managed source code using Git and GitHub to maintain project history, track changes, and support collaboration.

---

## Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Core programming language |
| Flask      | REST API development      |
| VS Code    | Development environment   |
| Postman    | API testing               |
| Git        | Version control           |
| GitHub     | Repository hosting        |
| JSON       | Data exchange format      |

---

## Project Structure

```text
question-difficulty-classifier/

├── app.py
├── classifier.py
├── test.py
├── requirements.txt
└── README.md
```

---

## API Endpoint

### Classify Question

**Endpoint**

```http
POST /classify
```

**URL**

```text
http://127.0.0.1:5000/classify
```

---

## Sample Request

```json
{
    "question": "Explain the working of Operating System"
}
```

---

## Sample Response

```json
{
    "difficulty": "Medium"
}
```

---

## Validation Example

### Request

```json
{}
```

### Response

```json
{
    "error": "Question is required"
}
```

---

## Classification Examples

| Question                                                           | Difficulty |
| ------------------------------------------------------------------ | ---------- |
| What is Python?                                                    | Easy       |
| Explain the working of an Operating System.                        | Medium     |
| Analyze Dijkstra Algorithm complexity and optimization techniques. | Hard       |

---

## Testing

The system was tested using:

* Easy-level questions
* Medium-level questions
* Hard-level questions
* Empty input validation
* Ambiguous question scenarios
* Multi-topic question scenarios

All test cases produced the expected outputs and confirmed correct API functionality.

---

## Results

The developed system successfully classifies assessment questions into Easy, Medium, and Hard categories. The application provides structured JSON responses, validates user inputs, and handles edge cases effectively. Testing confirmed reliable classification behavior and stable API performance.

---

## Future Enhancements

* Machine Learning-based classification
* Natural Language Processing (NLP) integration
* Advanced semantic analysis
* Database integration for question storage
* Difficulty score prediction

---

## GitHub Repository

Repository Link:

https://github.com/Vaishnavi060105/question-difficulty-classifier

---

## Author

**Vaishnavi Khopkar**

Internship Project – Assessment Intelligence Module
