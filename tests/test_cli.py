from unittest.mock import patch

import cli


@patch('cli.requests.get')
def test_list_items(mock_get, capsys):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [{'id': 1, 'product_name': 'A', 'price': 1, 'stock': 2}]
    cli.list_items()
    captured = capsys.readouterr()
    assert 'A - $' in captured.out
