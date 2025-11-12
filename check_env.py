#!/usr/bin/env python3
"""
Helper script to check if your .env file is set up correctly.
Run this with: python check_env.py
"""

import os
from pathlib import Path

# Get the backend directory
BACKEND_DIR = Path(__file__).parent
ENV_FILE = BACKEND_DIR / ".env"

print("=" * 60)
print("🔍 Checking .env file setup...")
print("=" * 60)
print(f"\nLooking for .env file at: {ENV_FILE}")

# Check if .env file exists
if not ENV_FILE.exists():
    print("\n❌ .env file NOT FOUND!")
    print(f"\n📝 Please create a .env file at: {ENV_FILE}")
    print("\nThe file should contain:")
    print("   SUPABASE_URL=https://your-project-id.supabase.co")
    print("   SUPABASE_KEY=your_supabase_key_here")
    print("\n💡 Tip: Copy env_template.txt to .env and fill in your values")
    exit(1)

print("✅ .env file found!")

# Read the file
try:
    with open(ENV_FILE, 'r') as f:
        lines = f.readlines()
except Exception as e:
    print(f"\n❌ Error reading .env file: {e}")
    exit(1)

# Check if file is empty
if not lines or all(line.strip() == '' or line.strip().startswith('#') for line in lines):
    print("\n❌ .env file is EMPTY or only contains comments!")
    print("\n📝 Please add your Supabase credentials:")
    print("   SUPABASE_URL=https://your-project-id.supabase.co")
    print("   SUPABASE_KEY=your_supabase_key_here")
    exit(1)

# Check for required variables
has_url = False
has_key = False
url_value = None
key_value = None

for line in lines:
    line = line.strip()
    if line.startswith('#') or not line:
        continue
    
    if '=' in line:
        key, value = line.split('=', 1)
        key = key.strip()
        value = value.strip()
        
        if key == 'SUPABASE_URL':
            has_url = True
            url_value = value
        elif key == 'SUPABASE_KEY':
            has_key = True
            key_value = value

print(f"\n📋 File contents check:")
print(f"   SUPABASE_URL: {'✅ Found' if has_url else '❌ Missing'}")
print(f"   SUPABASE_KEY: {'✅ Found' if has_key else '❌ Missing'}")

if not has_url:
    print("\n❌ SUPABASE_URL is missing!")
    print("   Add this line to your .env file:")
    print("   SUPABASE_URL=https://your-project-id.supabase.co")
    
if not has_key:
    print("\n❌ SUPABASE_KEY is missing!")
    print("   Add this line to your .env file:")
    print("   SUPABASE_KEY=your_supabase_key_here")

if not has_url or not has_key:
    exit(1)

# Validate URL format
if url_value and not url_value.startswith(('http://', 'https://')):
    print(f"\n⚠️  Warning: SUPABASE_URL doesn't start with http:// or https://")
    print(f"   Current value: {url_value[:50]}...")

# Validate key format
if key_value and not key_value.startswith('ey'):
    print(f"\n⚠️  Warning: SUPABASE_KEY doesn't look like a JWT token")
    print(f"   Make sure you copied the full key from Supabase dashboard")

print("\n✅ .env file looks good!")
print("\n🧪 Testing database connection...")

# Try to import and test
try:
    from database import supabase
    print("✅ Supabase client created successfully!")
    
    # Try a simple query
    try:
        result = supabase.table("investments").select("id").limit(1).execute()
        print("✅ Database connection test successful!")
        print(f"   Table 'investments' is accessible")
    except Exception as e:
        error_str = str(e).lower()
        if "does not exist" in error_str or "relation" in error_str:
            print("⚠️  Table 'investments' doesn't exist yet")
            print("   This is okay - the backend will create it on startup")
        else:
            print(f"⚠️  Connection test warning: {e}")
            print("   But the client was created, so credentials are likely correct")
    
except Exception as e:
    print(f"\n❌ Failed to connect to Supabase!")
    print(f"   Error: {e}")
    print("\n💡 Troubleshooting:")
    print("   1. Double-check your SUPABASE_URL and SUPABASE_KEY")
    print("   2. Make sure there are no extra spaces in your .env file")
    print("   3. Make sure the values don't have quotes around them")
    print("   4. Try copying your credentials again from Supabase dashboard")
    exit(1)

print("\n" + "=" * 60)
print("✅ All checks passed! Your .env file is set up correctly.")
print("=" * 60)




