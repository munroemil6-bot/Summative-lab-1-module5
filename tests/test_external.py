import pytest
from unittest.mock import patch

import openfood


def mocked_requests_get(*args, **kwargs):
    class MockResp:
        def __init__(self, json_data, status_code=200):
            self._json = json_data
            self.status_code = status_code

        def raise_for_status(self):
            if self.status_code != 200:
                raise Exception('bad')

        def json(self):
            return self._json

    if 'product' in args[0]:
        return MockResp({'status': 1, 'product': {'product_name': 'Mock Milk', 'brands': 'MockCo', 'code': '123'}})
    return MockResp({'products': [{'product_name': 'SearchMilk', 'brands': 'S', 'code': '321'}]})


@patch('openfood.requests.get', side_effect=mocked_requests_get)
def test_fetch_by_barcode(mock_get):
    p = openfood.fetch_by_barcode('123')
    assert p['product_name'] == 'Mock Milk'


@patch('openfood.requests.get', side_effect=mocked_requests_get)
def test_search_by_name(mock_get):
    p = openfood.search_by_name('milk')
    assert p['product_name'] == 'SearchMilk'
