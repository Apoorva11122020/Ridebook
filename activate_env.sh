#!/bin/bash

# Activate virtual environment
source .venv/bin/activate

# Set Django settings module
export DJANGO_SETTINGS_MODULE=social_network_backend.settings.local

echo "Virtual environment activated and Django settings configured!"
echo "You can now run Django commands like:"
echo "  python manage.py runserver"
echo "  python manage.py migrate"
echo "  python manage.py showmigrations" 