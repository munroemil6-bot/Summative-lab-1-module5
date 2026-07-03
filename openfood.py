import requests

BASE = 'https://world.openfoodfacts.org'


def fetch_by_barcode(barcode: str):
    try:
        r = requests.get(f"{BASE}/api/v0/product/{barcode}.json", timeout=5)
        r.raise_for_status()
        data = r.json()
        if data.get('status') == 1:
            return data.get('product')
    except requests.RequestException:
        return None
    return None


def search_by_name(name: str):
    try:
        params = {'search_terms': name, 'search_simple': 1, 'action': 'process', 'json': 1}
        r = requests.get(f"{BASE}/cgi/search.pl", params=params, timeout=5)
        r.raise_for_status()
        data = r.json()
        products = data.get('products') or []
        if products:
            return products[0]
    except requests.RequestException:
        return None
    return None
