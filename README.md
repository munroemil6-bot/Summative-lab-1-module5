# Inventory Management System (Flask)

Simple Flask REST API to manage inventory with OpenFoodFacts integration and a CLI.

Setup

1. Create a virtual env and install Python deps:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. (Optional) Install bootstrap locally:

```bash
npm install
```

Run the API

```bash
python app.py
```

Use the CLI (in another terminal):

```bash
python cli.py list
python cli.py add --name "Test" --price 2.5 --stock 10
```

Run tests

```bash
pytest -q
```
