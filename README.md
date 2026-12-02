# Roast & Rye — Django + Python

This package converts the existing Roast & Rye front-end into a Django project.

## Stack
- Python 3
- Django 5.x
- SQLite (development database)
- HTML5, CSS3 and JavaScript (existing responsive front-end)

## Run locally
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Create and activate a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install Django: `pip install -r requirements.txt`
5. Create database tables: `python manage.py migrate`
6. Load the sample menu: `python manage.py seed_menu`
7. Create an admin account: `python manage.py createsuperuser`
8. Start the server: `python manage.py runserver`
9. Open http://127.0.0.1:8000/

Admin dashboard: http://127.0.0.1:8000/admin/

## Django features included
- Django project configuration, URL routing, views, templates and CSRF protection
- SQLite models for menu items, reservations, reviews and orders
- Session-backed cart add/update/remove endpoints
- Table reservation form saves bookings to the database
- Review submission saved as pending until approved in Django admin
- Order records and order line items saved to the database
- Django admin management for menu, reservations, reviews and orders

## Important demo limitations
- The original browser interface still contains client-side cart/checkout display code. The Django endpoints and database workflows are scaffolded, but the front-end cart display is not yet fully synchronized with the Django session cart.
- Coupon codes currently show a demo message; discount calculation is not implemented server-side.
- UPI/card choices are interface-only. No real payment gateway is connected. Checkout currently records an order and clearly reports that payment was not processed.
- Email confirmation, authentication, production security settings, and deployment configuration are not included.
- Change `SECRET_KEY`, set `DEBUG=False`, configure `ALLOWED_HOSTS`, and use a production database before deployment.
