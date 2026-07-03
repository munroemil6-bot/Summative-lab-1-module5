# Inventory Management System (Flask)

Simple Flask REST API to manage inventory with OpenFoodFacts integration and a CLI.

## Setup

Using pipenv (recommended):

```bash
pipenv install
pipenv shell
```

## Run the API

```bash
python app.py
```

The app runs at `http://127.0.0.1:5000` with a web UI.

## Use the CLI

In another terminal:

```bash
pipenv run python cli.py list
pipenv run python cli.py add --name "Test" --price 2.5 --stock 10
pipenv run python cli.py find --name "Almond Milk" --price 3.99 --stock 5
pipenv run python cli.py update 1 --price 2.99
pipenv run python cli.py delete 1
```

## Run Tests

```bash
pipenv run pytest -q
```

## API Routes

- `GET /inventory` – List all items
- `GET /inventory/<id>` – Get single item
- `POST /inventory` – Create item
- `PATCH /inventory/<id>` – Update item
- `DELETE /inventory/<id>` – Delete item
- `GET /inventory/find?barcode=XXX` – Find from OpenFoodFacts and add

## Deploy to Render

1. Create a new Web Service on Render, connect this GitHub repo
2. Build command: `pip install -r requirements.txt` (or Render uses Pipfile automatically)
3. Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
4. Deploy and test at your Render URL
