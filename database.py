import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Get the directory where this file is located
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))

# Build the full path to .env file in the backend directory
ENV_PATH = os.path.join(BACKEND_DIR, ".env")

# Load environment variables from .env file
# This will look for .env in the backend directory
load_dotenv(dotenv_path=ENV_PATH)

# Get Supabase credentials from environment variables
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Validate that environment variables are set
if not SUPABASE_URL:
    raise ValueError(
        f"❌ SUPABASE_URL is not set!\n"
        f"   Please create a .env file at: {ENV_PATH}\n"
        f"   Add this line: SUPABASE_URL=your_supabase_url_here"
    )

if not SUPABASE_KEY:
    raise ValueError(
        f"❌ SUPABASE_KEY is not set!\n"
        f"   Please create a .env file at: {ENV_PATH}\n"
        f"   Add this line: SUPABASE_KEY=your_supabase_key_here"
    )

# Validate URL format (basic check)
if not SUPABASE_URL.startswith(("http://", "https://")):
    raise ValueError(
        f"❌ Invalid SUPABASE_URL format!\n"
        f"   URL should start with http:// or https://\n"
        f"   Current value: {SUPABASE_URL[:50]}..."
    )

# Validate key format (should be a JWT token, starts with 'ey')
if not SUPABASE_KEY.startswith("ey"):
    print(f"⚠️  Warning: SUPABASE_KEY doesn't look like a JWT token")
    print(f"   Make sure you're using the correct key from Supabase dashboard")

# Create Supabase client
try:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    print(f"✅ Supabase client initialized successfully")
    print(f"   URL: {SUPABASE_URL[:30]}...")
except Exception as e:
    raise ValueError(
        f"❌ Failed to create Supabase client!\n"
        f"   Error: {str(e)}\n"
        f"   Please check your SUPABASE_URL and SUPABASE_KEY in the .env file"
    )
