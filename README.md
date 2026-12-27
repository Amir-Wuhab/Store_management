# Store Management API

A REST API for a small store: products, customers and orders. Built with Django REST Framework.

## What it does

- Customers sign up and log in with their email, using JWT tokens
- Anyone can browse products; only staff can add, change or delete them
- Placing an order checks the stock and reduces it; deleting an order puts it back
- Customers see only their own account and orders; staff see everything

## Run it

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

| Variable | Purpose | Default |
|---|---|---|
| `DJANGO_SECRET_KEY` | Signs sessions and tokens | A new random key at each start |
| `DJANGO_DEBUG` | Debug mode | `true` (set `false` in production) |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated host names | Empty |

## Endpoints

| Path | Methods | Who |
|---|---|---|
| `/customer/create/` | POST | Anyone |
| `/customer/api/token/`, `/customer/api/token/refresh/` | POST | Anyone |
| `/customer/list/`, `/customer/retrieve/<id>/` | GET | The customer, or staff |
| `/customer/update/<id>/` | PUT, PATCH | The customer, or staff |
| `/customer/delete/<id>/` | DELETE | Staff |
| `/product/list/`, `/product/retrieve/<id>/` | GET | Anyone |
| `/product/create/`, `/product/update/<id>/`, `/product/delete/<id>/` | POST; PUT, PATCH; DELETE | Staff |
| `/order/create/` | POST | Logged-in customers |
| `/order/list/`, `/order/retrieve/<id>/` | GET | The customer, or staff |
| `/order/update/<id>/` | PUT, PATCH | The customer |
| `/order/delete/<id>/` | DELETE | The customer, or staff |

Send the access token with each protected request: `Authorization: Bearer <token>`

## Tests

```bash
python manage.py test
```

## Known limitation

Changing the quantity of an existing order does not adjust the product's stock yet.
