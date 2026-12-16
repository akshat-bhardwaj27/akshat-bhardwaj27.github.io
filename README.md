# Akshat Bhardwaj | Portfolio

My personal portfolio website. I'm a first-year B.Tech Computer Science student at Manipal University Jaipur, learning software development and AI engineering.

**Live site:** https://akshat-bhardwaj27.github.io

## Features

- Animated 3D network sphere with orbit trails
- Particle background that reacts to the cursor
- Custom targeting-reticle cursor
- Typing terminal intro and scroll animations
- Contact form connected to Supabase
- "Buy me a coffee" popup linking to Razorpay
- Responsive layout for desktop and mobile

## Built with

HTML, CSS, JavaScript, Canvas API, Supabase and Razorpay. Everything is in a single `index.html` file, with no build step.

## Run locally

1. Clone or download this repository.
2. Open `index.html` in a browser.

## Configuration

Edit the `CONFIG` object near the bottom of `index.html`:

| Key | Value |
|---|---|
| `SUPABASE_URL` | Supabase project URL |
| `SUPABASE_KEY` | Supabase **publishable** key (never the secret key) |
| `PAY_LINK` | Razorpay payment link |

If you reuse this code, replace these with your own values, along with the name, email and profile links.

## Database setup

Run this in the Supabase SQL Editor:

```sql
create table messages (
  id bigint generated always as identity primary key,
  name text not null check (char_length(name) <= 100),
  email text not null check (char_length(email) <= 200),
  message text not null check (char_length(message) <= 2000),
  created_at timestamptz default now()
);
alter table messages enable row level security;
grant insert on messages to anon;
create policy "anyone can send" on messages for insert to anon with check (true);
```

## Connect

- [GitHub](https://github.com/akshat-bhardwaj27)
- [LinkedIn](https://www.linkedin.com/in/akshatbhardwaj2027)
- [LeetCode](https://leetcode.com/u/akshatbhardwaj27/)
