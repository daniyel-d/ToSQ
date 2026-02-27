# TASK

## Clone & Setup

git clone repository

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

---

## Configuration

Before running anything, open `config.py` and update(Consider to do the same for the variables.robot file):

```python
VALID_PHONE    = "09xxxxxxxxx"
VALID_PASSWORD = "YourPassword"
BASE_URL       = "https://your-app.com"
```

---

## Run Python API Tests

```bash
# Run all tests + generate results.txt
python run_tests.py

```

---

## Run Robot Framework Tests

```bash
# Run all tests
robot --outputdir results tests/

# Run only smoke tests
robot --include smoke --outputdir results tests/

# Run only P1 priority
robot --include P1 --outputdir results tests/

# Override variables at runtime
robot --variable BASE_URL:https://staging.example.com \
      --variable VALID_PHONE:09121234567 \
      tests/
```

---

## Deactivate venv

```bash
deactivate
```