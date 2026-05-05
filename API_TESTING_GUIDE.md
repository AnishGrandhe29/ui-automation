# 🚀 The Ultimate Guide to API Testing with Python
Welcome to the master guide for API Automation. This document provides a production-grade blueprint for testing REST APIs using the **Pytest + Requests** ecosystem.

---

## 📑 Table of Contents
1. [Core Concepts](#1-core-concepts)
2. [Environment Setup](#2-environment-setup)
3. [Project Architecture](#3-project-architecture)
4. [Writing Your First Script](#4-writing-your-first-script)
5. [Advanced Testing Patterns](#5-advanced-testing-patterns)
6. [Best Practices](#6-best-practices)

---

## 1. Core Concepts <a name="1-core-concepts"></a>
API Testing focuses on the business logic layer of the software. Unlike UI testing, it is fast, stable, and allows you to catch bugs before they ever reach the frontend.

### The HTTP Anatomy
To test an API, you must understand:
- **Method**: GET (read), POST (create), PUT (update), DELETE (remove), PATCH (partial update).
- **Endpoint**: The URL path (e.g., `/api/v1/users`).
- **Headers**: Metadata like `Content-Type: application/json` or `Authorization: Bearer <token>`.
- **Payload (Body)**: Data sent to the server (usually JSON).
- **Response Code**: 2xx (Success), 4xx (Client Error), 5xx (Server Error).

---

## 2. Environment Setup <a name="2-environment-setup"></a>
We use `pytest` as the runner and `requests` as the HTTP engine.

```bash
# Install dependencies
pip install pytest requests python-dotenv jsonschema
```

---

## 3. Project Architecture <a name="3-project-architecture"></a>
A scalable API project should be modular. Do not hardcode URLs or tokens in your test files.

```text
api-automation/
├── tests/                # Test scripts
│   ├── test_users.py
│   └── conftest.py       # Global fixtures (Auth, Base URL)
├── clients/              # API Client wrappers (Abstraction layer)
│   └── user_client.py
├── data/                 # Test data (JSON/CSV)
│   └── users.json
├── utils/                # Helper functions (Config, Logging)
│   └── helpers.py
└── .env                  # Secrets and Environment variables
```

---

## 4. Writing Your First Script <a name="4-writing-your-first-script"></a>

### Step 1: Create an API Client (`clients/user_client.py`)
Encapsulating logic in a client makes tests readable.

```python
import requests
from utils.config import BASE_URL

class UserClient:
    def __init__(self):
        self.url = f"{BASE_URL}/users"

    def create_user(self, payload):
        return requests.post(self.url, json=payload)

    def get_user(self, user_id):
        return requests.get(f"{self.url}/{user_id}")
```

### Step 2: Write the Test (`tests/test_users.py`)
```python
import pytest
from clients.user_client import UserClient

def test_create_user_successfully():
    client = UserClient()
    payload = {
        "name": "John Doe",
        "email": "john@example.com"
    }
    
    response = client.create_user(payload)
    
    # Assertions
    assert response.status_code == 201
    assert response.json()["name"] == "John Doe"
    assert "id" in response.json()
```

---

## 5. Advanced Testing Patterns <a name="5-advanced-testing-patterns"></a>

### A. Authentication Handling
Use Pytest fixtures to inject tokens into tests automatically.

```python
# conftest.py
@pytest.fixture(scope="session")
def auth_token():
    # Logic to login and get token
    return "eyJhbG..."

# test_feature.py
def test_secure_endpoint(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = requests.get(URL, headers=headers)
    assert response.status_code == 200
```

### B. JSON Schema Validation
Ensure the API doesn't just return data, but returns it in the *correct format*.

```python
from jsonschema import validate

user_schema = {
    "type": "object",
    "properties": {
        "id": {"type": "number"},
        "name": {"type": "string"}
    },
    "required": ["id", "name"]
}

def test_validate_response_schema():
    response = requests.get(URL)
    validate(instance=response.json(), schema=user_schema)
```

---

## 6. Best Practices <a name="6-best-practices"></a>

1. **Negative Testing**: Always test invalid inputs (missing fields, wrong data types). Expect 400 or 422 codes.
2. **Independent Tests**: One test should not depend on the outcome of another.
3. **Clean Up Data**: If you create a user in a test, delete them at the end (using a teardown fixture).
4. **Environment Isolation**: Use `.env` files to switch between `STAGING`, `UAT`, and `PROD`.
5. **Detailed Logging**: Print the Request URL, Method, and Response Body on failure to make debugging easier.

---
*Created by Antigravity AI - Empowering Automation Quality.*
