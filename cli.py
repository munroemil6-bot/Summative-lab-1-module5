import argparse
import requests
import sys

API = 'http://127.0.0.1:5000'


def list_items():
    r = requests.get(f"{API}/inventory")
    r.raise_for_status()
    items = r.json()
    for i in items:
        print(f"{i['id']}: {i['product_name']} - ${i.get('price')} (stock: {i.get('stock')})")


def view_item(item_id):
    r = requests.get(f"{API}/inventory/{item_id}")
    if r.status_code == 404:
        print('Not found')
        return
    r.raise_for_status()
    print(r.json())


def add_item(args):
    payload = {
        'product_name': args.name,
        'brands': args.brand,
        'barcode': args.barcode,
        'price': args.price,
        'stock': args.stock,
    }
    r = requests.post(f"{API}/inventory", json=payload)
    r.raise_for_status()
    print('Added:', r.json())


def update_item(args):
    payload = {}
    if args.price is not None:
        payload['price'] = args.price
    if args.stock is not None:
        payload['stock'] = args.stock
    if not payload:
        print('Nothing to update')
        return
    r = requests.patch(f"{API}/inventory/{args.id}", json=payload)
    if r.status_code == 404:
        print('Not found')
        return
    r.raise_for_status()
    print('Updated:', r.json())


def delete_item(item_id):
    r = requests.delete(f"{API}/inventory/{item_id}")
    if r.status_code == 404:
        print('Not found')
        return
    print(r.json())


def find_and_add(args):
    params = {}
    if args.barcode:
        params['barcode'] = args.barcode
    if args.name:
        params['name'] = args.name
    if args.price:
        params['price'] = args.price
    if args.stock:
        params['stock'] = args.stock
    r = requests.get(f"{API}/inventory/find", params=params)
    if r.status_code != 201:
        print('Failed:', r.text)
        return
    print('Added from external:', r.json())


def main(argv=None):
    parser = argparse.ArgumentParser(description='Inventory CLI')
    sub = parser.add_subparsers(dest='cmd')

    sub.add_parser('list')
    p_view = sub.add_parser('view')
    p_view.add_argument('id', type=int)

    p_add = sub.add_parser('add')
    p_add.add_argument('--name', required=True)
    p_add.add_argument('--brand', default='')
    p_add.add_argument('--barcode', default='')
    p_add.add_argument('--price', type=float, default=0.0)
    p_add.add_argument('--stock', type=int, default=0)

    p_update = sub.add_parser('update')
    p_update.add_argument('id', type=int)
    p_update.add_argument('--price', type=float)
    p_update.add_argument('--stock', type=int)

    p_delete = sub.add_parser('delete')
    p_delete.add_argument('id', type=int)

    p_find = sub.add_parser('find')
    p_find.add_argument('--barcode')
    p_find.add_argument('--name')
    p_find.add_argument('--price', type=float)
    p_find.add_argument('--stock', type=int)

    args = parser.parse_args(argv)
    if args.cmd == 'list':
        list_items()
    elif args.cmd == 'view':
        view_item(args.id)
    elif args.cmd == 'add':
        add_item(args)
    elif args.cmd == 'update':
        update_item(args)
    elif args.cmd == 'delete':
        delete_item(args.id)
    elif args.cmd == 'find':
        find_and_add(args)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
