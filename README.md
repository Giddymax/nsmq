# Quiz Draw

A small, responsive ballot for six schools assigned randomly to Contest 1 or Contest 2, with three places in each contest. Every listed school can be selected and entered once.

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

The six selectable schools are Bomso Advent, Asuom Presby, Asuom Roman Catholic, Asuom DGM, Asuom New Ideal, and Asuom Jasper Community School. Each may enter once; the database randomly assigns entries to Contest 1 or Contest 2, with a maximum of three schools in each.

When you run the updated schema in an existing project, its one-time migration archives the previous ballot in the private `quiz_entries_archive_20261201` table and clears the active ballot. Later schema runs do not clear the new draw.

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

The updated schema archives the previous draw and clears the active table. When all six schools have entered, the ballot reveals a **Download final results PDF** button with the actual random assignments. The PDF downloads as `contest-draw-result.pdf`.
