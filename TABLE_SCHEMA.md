# Investments Table Schema

## Required Columns

The `investments` table in Supabase must have the following columns:

| Column Name | Type | Description |
|------------|------|-------------|
| `id` | BIGSERIAL | Primary key, auto-generated |
| `borrower` | TEXT | Borrower name |
| `principal_original` | NUMERIC | Original principal amount |
| `principal_current` | NUMERIC | Current principal amount |
| `purchase_start_date` | TEXT | Purchase start date |
| `purchase_end_date` | TEXT | Purchase end date |
| `option_fee_original` | NUMERIC | Original option fee |
| `option_fee_current` | NUMERIC | Current option fee |
| `interest_rate` | NUMERIC | Interest rate percentage |
| `admin` | TEXT | Admin field |
| `split_niagara` | NUMERIC | Niagara percentage split (e.g., 61.54) |
| `split_denali` | NUMERIC | Denali percentage split (e.g., 38.46) |
| `split_teton` | NUMERIC | Teton percentage split (e.g., 0.00) |
| `amount_owed` | NUMERIC | Amount owed |
| `amount_paid` | NUMERIC | Amount paid |
| `payment_date` | TEXT | Payment date |
| `created_at` | TIMESTAMP | Auto-generated timestamp |

## SQL to Update Existing Table

If you have an existing table, run this SQL in Supabase SQL Editor to update it:

```sql
-- Drop old columns if they exist (adjust based on your current schema)
ALTER TABLE investments DROP COLUMN IF EXISTS principal;
ALTER TABLE investments DROP COLUMN IF EXISTS percentage_split;
ALTER TABLE investments DROP COLUMN IF EXISTS admin;

-- Add new columns
ALTER TABLE investments 
ADD COLUMN IF NOT EXISTS principal_original NUMERIC,
ADD COLUMN IF NOT EXISTS principal_current NUMERIC,
ADD COLUMN IF NOT EXISTS purchase_start_date TEXT,
ADD COLUMN IF NOT EXISTS purchase_end_date TEXT,
ADD COLUMN IF NOT EXISTS option_fee_original NUMERIC,
ADD COLUMN IF NOT EXISTS option_fee_current NUMERIC,
ADD COLUMN IF NOT EXISTS admin TEXT,
ADD COLUMN IF NOT EXISTS split_niagara NUMERIC,
ADD COLUMN IF NOT EXISTS split_denali NUMERIC,
ADD COLUMN IF NOT EXISTS split_teton NUMERIC;

-- Make columns NOT NULL (after adding data or setting defaults)
-- ALTER TABLE investments ALTER COLUMN principal_original SET NOT NULL;
-- (Repeat for each column after ensuring data exists)
```

## Expected Frontend JSON Format

The frontend should send data in this format:

```json
{
  "borrower": "Example Borrower",
  "principal_original": 1000000.00,
  "principal_current": 950000.00,
  "purchase_start_date": "2025-01-01",
  "purchase_end_date": "2025-12-31",
  "option_fee_original": 50000.00,
  "option_fee_current": 47500.00,
  "interest_rate": 5.25,
  "admin": "Adamas",
  "split_niagara": 61.54,
  "split_denali": 38.46,
  "split_teton": 0.00,
  "amount_owed": 100000.00,
  "amount_paid": 50000.00,
  "payment_date": "2025-11-12"
}
```




