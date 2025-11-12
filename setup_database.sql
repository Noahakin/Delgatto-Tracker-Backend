-- SQL script to create the investments table in Supabase
-- Run this in the Supabase SQL Editor

CREATE TABLE IF NOT EXISTS investments (
  id BIGSERIAL PRIMARY KEY,
  borrower TEXT NOT NULL,
  principal NUMERIC NOT NULL,
  interest_rate NUMERIC NOT NULL,
  payment_date TEXT NOT NULL,
  amount_paid NUMERIC NOT NULL,
  amount_owed NUMERIC NOT NULL,
  percentage_split TEXT NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Enable Row Level Security (optional, for production)
-- ALTER TABLE investments ENABLE ROW LEVEL SECURITY;

-- Create a policy to allow all operations (for development)
-- For production, you should create more restrictive policies
-- CREATE POLICY "Allow all operations" ON investments
--   FOR ALL
--   USING (true)
--   WITH CHECK (true);

