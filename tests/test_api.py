import pytest
from app import app, inventory


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c


def test_get_inventory(client):
    rv = client.get('/inventory')
    assert rv.status_code == 200
    data = rv.get_json()
    assert isinstance(data, list)


def test_add_update_delete(client):
    # add
    payload = {'product_name': 'X', 'brands': 'Y', 'price': 1.5, 'stock': 5}
    rv = client.post('/inventory', json=payload)
    assert rv.status_code == 201
    item = rv.get_json()
    item_id = item['id']

    # update
    rv = client.patch(f'/inventory/{item_id}', json={'price': 2.0})
    assert rv.status_code == 200
    assert rv.get_json()['price'] == 2.0

    # delete
    rv = client.delete(f'/inventory/{item_id}')
    assert rv.status_code == 200
