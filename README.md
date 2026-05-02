# 🔥 DataForge — Master Data Engineering

A gamified, free-resource-only learning platform that takes you from zero to job-ready data engineer in 20 weeks. Built with Streamlit.

## Features

- 🗺️ **20-Week Structured Roadmap** — Beginner → Intermediate → Professional
- 🎮 **XP & Level System** — Earn XP, level up from Data Curious to Data Legend
- 🎯 **Daily Challenges** — 5 fresh challenges every day with streak multipliers
- 🍅 **Focus Timer** — Built-in Pomodoro timer for distraction-free study
- 📊 **Weekly Report Card** — Track progress vs last week with smart recommendations
- 🏆 **Achievement Wall** — Badges, heatmap, level progression, and progress certificate
- 📅 **Daily Planner** — Plan, start, and complete study days with score tracking
- 🔥 **Streak System** — Consecutive study days = higher XP multiplier (up to x2.0)
- 👤 **User Profile** — Personalize with your name and avatar
- 📚 **Free Resources Only** — Curated videos, docs, and practice links
- 🧠 **Quiz Zone** — Self-check quizzes on Python, SQL, Airflow, Spark
- 🎤 **Interview Prep** — Common data engineering interview Q&As
- 🎓 **Progress Certificate** — Shareable completion card

## Run Locally

```powershell
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Deploy to Streamlit Community Cloud (Free)

This is the easiest way to get a public URL like `dataforge.streamlit.app`:

1. **Create a GitHub account** if you don't have one → [github.com](https://github.com/)
2. **Create a new repository** named `dataforge` (or any name you like)
3. **Push this folder** to GitHub:
   ```powershell
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/dataforge.git
   git push -u origin main
   ```
4. **Go to** [streamlit.io/cloud](https://streamlit.io/cloud) and sign in with GitHub
5. **Click "New app"** → Select your repo → Set main file to `app.py`
6. **Choose your subdomain** → e.g., `dataforge` so your URL becomes `dataforge.streamlit.app`
7. **Click Deploy** — your app will be live in under 2 minutes!

### Custom Domain (Optional)

If you want a custom domain like `dataforge.dev`:
1. Buy a domain from Namecheap, Cloudflare, or Google Domains
2. In Streamlit Cloud settings, add your custom domain
3. Point your domain's CNAME record to `cname.streamlit.app`

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | Streamlit |
| Charts | Altair + Pandas |
| Persistence | Local JSON file |
| Language | Python 3.10+ |

## Notes

- All resources are intentionally **free-only**
- No paid APIs or accounts needed
- Progress is saved locally in `progress_data.json`
- On Streamlit Cloud, each user session gets fresh state (progress resets on reload)

## For Persistent Cloud Storage

If you want progress to persist across sessions on the cloud, consider:
- Adding **Streamlit authentication** with `st.experimental_user`
- Connecting a **free database** (Supabase, PlanetScale, or Google Sheets API)
- Using **browser localStorage** via `streamlit-javascript` component
