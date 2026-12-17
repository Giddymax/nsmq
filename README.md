# Quiz Draw

A small, responsive ballot for six schools assigned to Contests 1 and 3. Asuom Presby, Asuom Roman Catholic, Asuom DGM, and Bomso Advent are in Contest 1. Asuom New Ideal and Asuom Jasper Community School are in Contest 3. Bomso Advent is the only school that can submit an entry; that submission completes the four-school Contest 1 lineup.

## Supabase setup

1. Create a Supabase project.
2. Open its SQL Editor and run [`supabase/schema.sql`](supabase/schema.sql).
3. Copy `.env.example` to `.env.local` and fill in the project URL and anon/publishable key from **Project Settings → API**.
4. Install and run locally:

   ```sh
   npm install
   npm run dev
   ```

The browser only uses the Supabase anon key. The table has RLS enabled and no direct client table permissions; ballot entry and public capacity totals are exposed through narrowly scoped database functions. Do not put a service role key in the browser.

The six schools and their contest assignments are fixed: Contest 1 has Asuom Presby, Asuom Roman Catholic, Asuom DGM, and Bomso Advent; Contest 3 has Asuom New Ideal and Asuom Jasper Community School. The dropdown shows the assigned schools as unavailable and allows only Bomso Advent to be entered once.

When you run the updated schema in an existing project, its one-time migration archives the previous ballot in the private `quiz_entries_archive_20261201` table, clears the active ballot, then seeds the five fixed assignments. It only permits Bomso Advent as the final public entry. Later schema runs do not clear or reseed the active draw.

## Deploy to Vercel

Import the GitHub repository into Vercel, select the Vite framework preset, and add `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY` as project environment variables. Vercel builds with `npm run build` and serves `dist/`.

## GitHub

Create an empty repository on GitHub, then from this folder:

```sh
git init
git add .
git commit -m "Build quiz draw ballot"
git branch -M main
git remote add origin https://github.com/YOUR-ACCOUNT/YOUR-REPOSITORY.git
git push -u origin main
```

The updated schema archives the previous draw, clears the active table, seeds the five fixed school assignments, and allows Bomso Advent to complete Contest 1 once. When all six assignments are present, the ballot reveals a **Download final results PDF** button. The PDF downloads as `contest-draw-result.pdf`.
