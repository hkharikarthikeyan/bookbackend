# RGCCO Backend

Python + FastAPI + Supabase backend for reviews.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Add your Supabase credentials to `.env`:
```
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_key
```

3. Run the server:
```bash
uvicorn main:app --reload
```

4. Test connection:
```
GET http://localhost:8000/
```

## Supabase Table Setup

Run this SQL in your Supabase SQL editor:

```sql
create table reviews (
  id uuid default gen_random_uuid() primary key,
  name text not null,
  role text,
  rating int check (rating >= 1 and rating <= 5),
  text text not null,
  created_at timestamp default now()
);

-- Enable RLS
alter table reviews enable row level security;

-- Allow anyone to read reviews
create policy "Anyone can read reviews"
  on reviews for select
  using (true);

-- Allow anyone to insert reviews
create policy "Anyone can insert reviews"
  on reviews for insert
  with check (true);
```

## API Endpoints

- `GET /api/reviews` — fetch all reviews
- `POST /api/reviews` — submit a new review
