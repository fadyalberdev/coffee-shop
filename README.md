# Cozy Coffee Shop

[![Tests](https://github.com/fadyalberdev/coffee-shop/actions/workflows/tests.yml/badge.svg)](https://github.com/fadyalberdev/coffee-shop/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3-000000?logo=flask&logoColor=white)

A full-stack coffee shop store built with **Flask** and **SQLAlchemy**. Customers browse and filter the menu, keep a cart and check out with cash or Stripe. Admins manage products, users and orders.

| Menu | Cart |
|---|---|
| ![Menu with search and filters](docs/screenshots/menu.png) | ![Shopping cart](docs/screenshots/cart.png) |
| **Checkout** | **Admin dashboard** |
| ![Checkout with shipping details](docs/screenshots/checkout.png) | ![Admin dashboard with users and orders](docs/screenshots/admin.png) |

## Features

- **Catalog**: search, drinks/food categories, and price-range filters
- **Accounts**: registration, login, and password reset by emailed link
- **Cart**: add, update and remove items with live totals (AJAX)
- **Checkout**: shipping details, then cash, a demo card form, or **Stripe hosted checkout**, with a 20% discount applied on the server
- **Order lifecycle**: Stripe orders stay `pending` until paid and are cancelled automatically if they expire
- **Admin dashboard**: product CRUD with image upload, user management, and all orders
- **JSON API**: `/api/products` (public) and `/api/orders` (admin only)

## Security

| Concern | How it's handled |
|---|---|
| Passwords | Hashed with Werkzeug. Legacy plaintext passwords are upgraded on next login. |
| CSRF | Flask-WTF `CSRFProtect` on every POST form. jQuery AJAX sends the token in an `X-CSRFToken` header. |
| Password reset | Signed link that expires after 30 minutes and stops working once used. The request form never reveals whether an email has an account. |
| Secrets | `SECRET_KEY`, `ADMIN_PASSWORD` and the Stripe key come from the environment. Nothing secret is committed. |
| Access control | Admin routes check `is_admin`. Users can only change their own cart items. |
| Redirects | Login's `?next=` follows local paths only (no open redirect). |
| Payments | Prices are calculated on the server. Real card data only goes to Stripe's hosted page. The "card" option is a **demo form**: it validates the format but charges nothing and stores nothing. |

## Tech stack

- **Backend:** Flask 3, Flask-SQLAlchemy, Flask-Login, Flask-WTF
- **Database:** SQLite by default (`DATABASE_URL` overrides it)
- **Frontend:** Jinja2 templates, Bootstrap 5, jQuery
- **Payments:** Stripe Checkout
- **Testing / CI:** pytest, GitHub Actions

## Getting started

```bash
git clone https://github.com/fadyalberdev/coffee-shop.git
cd coffee-shop
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # optional: set SECRET_KEY, ADMIN_PASSWORD, Stripe key
python wsgi.py                    # or: flask --app app run --debug
```

Open http://localhost:5000. On first run the database is created and seeded with sample products and an `admin` account. The admin password is `ADMIN_PASSWORD` from `.env`. If that's not set, a random one is generated and printed in the terminal.

**Password reset emails:** this demo has no mail server, so the reset link is written to the server log. To send real emails, replace `send_password_reset()` in `app.py`.

**Production:** `gunicorn wsgi:app`, with `SECRET_KEY` and `ADMIN_PASSWORD` set.

## Tests

```bash
python -m pytest -q
```

The 13 tests cover registration and login, menu filters, checkout and order records, Stripe configuration, expiry of pending orders, cart validation, admin seeding, the password-reset flow, CSRF enforcement and redirect safety. They run against an in-memory database, so your local data is never touched.

## Project structure

```
app.py              models, routes, seeding
wsgi.py             entry point (creates the database and seeds data)
templates/          Jinja2 pages
static/             CSS and product images
tests/              pytest suite (conftest.py sets up the in-memory database)
docs/screenshots/   images used in this README
```

## License

This project is provided for educational purposes.
