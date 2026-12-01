# Quiz Draw

A small, responsive ballot for seven schools and two quiz contests. Each school can enter once. Contest 1 has four places and Contest 2 has three. Assignment is random among contests that still have space, and the database serializes entries so concurrent submissions cannot overfill a contest.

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

The seven eligible schools are Bomso Advent, Asuom DGM, Asuom Jasper Community School, Asuom Presby, Asuom Roman Catholic, Tweapease Salvation Army, and Asuom New Ideal. Each can enter once. The draw assigns entries to Contest 1 (maximum 4) or Contest 2 (maximum 3), selecting randomly from contests that still have room.

When you run the updated schema in an existing project, its one-time migration copies the previous ballot to the private `quiz_entries_archive_20261201` table and starts the new seven-place ballot empty. Later schema runs do not clear the new ballot.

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

When all seven entries are assigned, the ballot reveals a **Download final results PDF** button. It retrieves the complete list through `get_final_draw_results`, which only returns results after both contests are full. The PDF downloads as `contest-draw-result.pdf`.
