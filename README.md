# Unit Testing Assignment – Flask Application with Unit, Integration & E2E Tests

This project is a sample Flask-based web application built to demonstrate **unit tests**, **integration tests**, and **end-to-end (E2E)** tests using **pytest** and **Selenium**.

## 📁 Project Structure

```
unit-testing-assignment/
│
├── app/
│   ├── app.py
│   ├── models.py
│   ├── __init__.py
│   └── templates/
│       └── index.html
│
├── tests/
│   ├── unit/
│   │   └── test_models.py
│   ├── integration/
│   │   └── test_api.py
│   └── e2e/
│       └── test_e2e.py
│
├── requirements.txt
└── README.md
```

## 🚀 Features

### ✔ Flask Web App
- Display items  
- Add items through API and UI  

### ✔ Unit Tests
- Model logic validation  
- ID reset tests  

### ✔ Integration Tests
- API route testing using Flask test client  

### ✔ End-to-End Tests (Selenium)
- Headless Chrome testing  
- UI automation workflow  
- Adds item and verifies DOM  

---

## 🛠 Installation

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🧪 Running Tests

Run all tests:

```
pytest -q
```

Run specific test groups:

```
pytest tests/unit -q
pytest tests/integration -q
pytest tests/e2e -q
```

---

## 🌐 Running the Application

```
python -m app.app
```

Then open:

```
http://localhost:5000
```


## ✔ Technologies Used

- Python 3.x  
- Flask  
- Selenium  
- Pytest  


---

---
![Screenshot of all the test passing](image.png)
![Web Application](image-1.png)
---
## 📄 License
This project is for educational purposes only.

