# Environment Variables Setup Guide

## Quick Setup

1. **Create a `.env` file** in the `backend` directory (same folder as `database.py`)

2. **Add your Supabase credentials** to the `.env` file:

```env
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_KEY=your_supabase_key_here
```

## Where to Find Your Supabase Credentials

### Step 1: Get Your Supabase URL

1. Go to [Supabase Dashboard](https://app.supabase.com)
2. Select your project
3. Go to **Settings** → **API**
4. Copy the **Project URL** (looks like: `https://xxxxx.supabase.co`)
5. Paste it in your `.env` file as `SUPABASE_URL`

### Step 2: Get Your Supabase Key

You have two options:

#### Option A: Anon Key (Recommended for most use cases)
1. In the same **Settings** → **API** page
2. Copy the **anon/public** key (starts with `eyJ...`)
3. Paste it in your `.env` file as `SUPABASE_KEY`

#### Option B: Service Role Key (For automatic table creation)
1. In **Settings** → **API**
2. Copy the **service_role** key (starts with `eyJ...`)
3. **⚠️ WARNING**: This key has admin privileges. Keep it secret!
4. Paste it in your `.env` file as `SUPABASE_KEY`

## Example .env File

```env
SUPABASE_URL=https://abcdefghijklmnop.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImFiY2RlZmdoaWprbG1ub3AiLCJyb2xlIjoiYW5vbiIsImlhdCI6MTY0MDAwMDAwMCwiZXhwIjoxOTU1NTU1NTU1fQ.example_signature_here
```

## Verify Your Setup

1. Make sure your `.env` file is in the `backend` directory
2. The file should be named exactly `.env` (with the dot at the beginning)
3. No spaces around the `=` sign
4. No quotes needed around the values (unless they contain spaces)

## Troubleshooting

### Error: "SUPABASE_URL is not set"
- Check that your `.env` file exists in the `backend` directory
- Verify the file is named `.env` (not `env.txt` or `.env.txt`)
- Make sure the line starts with `SUPABASE_URL=` (no spaces)

### Error: "SUPABASE_KEY is not set"
- Check that you have a line starting with `SUPABASE_KEY=` in your `.env` file
- Make sure there are no extra spaces or quotes

### Error: "Invalid SUPABASE_URL format"
- Your URL should start with `https://` or `http://`
- Make sure you copied the full URL from Supabase dashboard

### Error: "Failed to create Supabase client"
- Double-check your URL and key are correct
- Make sure there are no extra spaces or newlines in your `.env` file
- Try copying the credentials again from Supabase dashboard

## Security Notes

- **Never commit your `.env` file to git** (it's already in `.gitignore`)
- **Never share your service_role key** publicly
- The anon key is safe to use in frontend code, but service_role key should only be used in backend




