# Destination Nepal

A Django web application for travel information about Nepal.

## Setup Instructions

1. **Install Dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **Run Migrations:**
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create Superuser (for Admin Panel):**
   ```
   python manage.py createsuperuser
   ```

4. **Run the Development Server:**
   ```
   python manage.py runserver
   ```

5. **Access the Application:**
   - Homepage: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## Features

- **Homepage:** Lists all destinations with images, names, and locations.
- **Destination Detail Page:** Shows detailed information about a destination, including trek routes.
- **Admin Panel:** Allows easy addition and editing of destinations and trek routes.
- **Responsive Design:** Uses Bootstrap for a clean, mobile-friendly interface.
- **Media Handling:** Supports image uploads for destinations.

## Project Structure

```
travel_site/
├── manage.py
├── requirements.txt
├── README.md
├── travel_site/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── destinations/
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── templates/
│   ├── base.html
│   ├── index.html
│   └── detail.html
├── static/
└── media/
```

## Notes

- Ensure you have Python and pip installed.
- The application uses SQLite as the database.
- Images are stored in the `media/destinations/` directory.
- For production, update `SECRET_KEY` and set `DEBUG = False`.