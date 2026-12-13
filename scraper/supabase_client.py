from supabase import create_client
from django.conf import settings

# Initialize Supabase Client
supabase = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)

# Initialize Supabase Admin Client (for bypassing rate limits)
if getattr(settings, "SUPABASE_SERVICE_KEY", None):
    supabase_admin = create_client(settings.SUPABASE_URL, settings.SUPABASE_SERVICE_KEY)
else:
    supabase_admin = None
