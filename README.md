# Cozy Coffee Shop

A full-stack coffee shop e-commerce web application built with **Flask**. It supports product browsing, user authentication, a shopping cart, checkout with multiple payment methods (including Stripe hosted checkout), and a complete admin dashboard for managing products, users, and orders.

## Features

- **Product catalog** with search, category filtering (drinks / food), and price range filters
- **User accounts** with registration, login/logout, and password reset
- **Shopping cart** with quantity updates and live totals
- **Checkout** supporting cash, card, and Stripe hosted payments, with an automatic 20% discount
- **Order management** including auto-cancellation of expired pending Stripe orders
- **Admin dashboard** to add/edit/delete products (with image upload), manage users, and view all orders
- **JSON API** endpoints for products (`/api/products`) and orders (`/api/orders`)
- **Secure passwords** hashed with Werkzeug

## Tech Stack

- **Backend:** Flask 3, Flask-SQLAlchemy, Flask-Login
- **Database:** SQLite (via SQLAlchemy)
- **Payments:** Stripe
- **Server:** Gunicorn (production), Flask dev server (local)
- **Testing:** pytest

## Project Structure

```
.
├── app.py              # Main application: models, routes, seeding
├── wsgi.py             # WSGI entry point (creates DB + seeds data)
├── requirements.txt    # Python dependencies
├── templates/          # Jinja2 HTML templates
├── static/             # CSS, JS, and uploaded images
└── tests/              # pytest test suite
```

## Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/fadyalberdev/coffee-shop.git
cd coffee-shop

# (Optional) create a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root for optional Stripe support:

```env
STRIPE_SECRET_KEY=sk_test_your_key_here
STRIPE_CURRENCY=usd
```

> If `STRIPE_SECRET_KEY` is not set, Stripe checkout is disabled while cash and card payments still work.

### Running the App

```bash
# Development
python wsgi.py
# or
flask --app app run --debug
```

For production:

```bash
gunicorn wsgi:app
```

The app will be available at `http://localhost:5000`. On first run, the database is created and seeded with sample products and an admin account.

## Default Admin Credentials

The app seeds an admin user on startup:

- **Username:** `admin`
- **Password:** `admin123`

> Change these credentials before deploying to production.

## Running Tests

```bash
pytest
```

## License

This project is provided for educational purposes.
