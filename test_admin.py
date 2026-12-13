import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Amaze.settings')
django.setup()

from scraper.supabase_client import supabase

try:
    res = supabase.auth.admin.create_user({
        'email': 'test_admin_api5@example.com',
        'password': 'testpassword123',
        'email_confirm': True
    })
    print('Success:', res.user.email)
except Exception as e:
    print('Error:', e)
