# Investment Tracking Backend

A FastAPI backend server for the investment tracking platform with Supabase database integration.

## Prerequisites

- Python 3.8 or higher
- A Supabase account (sign up at https://supabase.com)

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or if you prefer using a virtual environment (recommended):
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Set Up Supabase

1. **Create a Supabase Project:**
   - Go to https://supabase.com and sign up/login
   - Create a new project
   - Wait for the project to be fully provisioned

2. **Get Your Supabase Credentials:**
   - In your Supabase project dashboard, go to **Settings** → **API**
   - Copy your **Project URL** (this is your `SUPABASE_URL`)
   - Copy your **anon/public key** (this is your `SUPABASE_KEY`)

3. **Create the Investments Table:**
   - Go to **Table Editor** in your Supabase dashboard
   - Click **New Table**
   - Name it `investments`
   - Add the following columns:
     - `id` - Type: `int8`, Primary Key, Auto-increment
     - `borrower` - Type: `text`
     - `principal` - Type: `numeric`
     - `interest_rate` - Type: `numeric`
     - `payment_date` - Type: `text` (or `date` if you prefer)
     - `amount_paid` - Type: `numeric`
     - `amount_owed` - Type: `numeric`
     - `admin` - Type: `text`
   - Click **Save**

   **SQL Alternative:** You can also run this SQL in the SQL Editor:
   ```sql
   CREATE TABLE investments (
     id BIGSERIAL PRIMARY KEY,
     borrower TEXT NOT NULL,
     principal NUMERIC NOT NULL,
     interest_rate NUMERIC NOT NULL,
     payment_date TEXT NOT NULL,
     amount_paid NUMERIC NOT NULL,
     amount_owed NUMERIC NOT NULL,
     admin TEXT NOT NULL,
     created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
   );
   ```

4. **Set Up Environment Variables:**
   
   Create a `.env` file in the `backend` directory:
   ```bash
   SUPABASE_URL=your_supabase_project_url
   SUPABASE_KEY=your_supabase_anon_key
   ```
   
   **Example `.env` file:**
   ```
   SUPABASE_URL=https://xxxxxxxxxxxxx.supabase.co
   SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   ```
   
   **Important:** Never commit the `.env` file to version control. Add it to `.gitignore`.

## Running the Server

Start the backend server with:

```bash
uvicorn main:app --reload
```

The server will start on `http://127.0.0.1:8000`

The `--reload` flag enables auto-reload on code changes (useful for development).

**Note:** The backend runs on port 8000. If you're running the frontend HTTP server, make sure it's on a different port (e.g., 8080) to avoid conflicts. You can start the frontend server with:
```bash
cd ../frontend
python -m http.server 8080
```

## API Endpoints

- **GET /** - Health check endpoint
- **POST /investments** - Create a new investment record (stores in Supabase)
- **GET /investments** - Get all investment records from Supabase
- **GET /investments/{investment_id}** - Get a specific investment by ID

## Testing

Once the server is running:

1. Submit the frontend form → data gets sent to the backend and stored in Supabase
2. Visit `http://127.0.0.1:8000/investments` to see all saved records
3. Visit `http://127.0.0.1:8000/docs` for interactive API documentation (Swagger UI)
4. Check your Supabase dashboard → Table Editor → `investments` table to see the data

## Data Persistence

- All data is now stored permanently in Supabase (PostgreSQL database)
- Data persists even after restarting the backend server
- You can view and manage data directly in the Supabase dashboard

## Troubleshooting

### "SUPABASE_URL and SUPABASE_KEY environment variables must be set"
- Make sure you've created a `.env` file in the `backend` directory
- Verify the environment variables are set correctly
- Restart the server after creating/updating the `.env` file

### Connection errors
- Verify your Supabase URL and key are correct
- Check that your Supabase project is active
- Ensure the `investments` table exists in your Supabase project

### Table not found errors
- Make sure you've created the `investments` table in Supabase
- Verify the table name matches exactly (case-sensitive)
- Check that all required columns exist
