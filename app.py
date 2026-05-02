import hashlib
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from content import (
    BEGINNER_PLAYBOOK,
    DAILY_CHALLENGES,
    ENTRY_LEVEL_SKILLS,
    GLOSSARY,
    INTERVIEW_PREP,
    JOB_PREP,
    LEVEL_THRESHOLDS,
    MOTIVATIONAL_QUOTES,
    PROJECT_CHECKLIST,
    PROJECTS,
    QUIZZES,
    ROADMAP,
    SKILL_MATRIX,
    WEEKLY_PLAN,
    WEEKLY_TEMPLATES,
)


DATA_FILE = Path(__file__).with_name("progress_data.json")
TODAY = date.today().isoformat()


st.set_page_config(
    page_title="DataForge — Master Data Engineering",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');
        @keyframes orbFloat1 { 0%,100%{transform:translate(0,0) scale(1);} 50%{transform:translate(40px,-30px) scale(1.1);} }
        @keyframes orbFloat2 { 0%,100%{transform:translate(0,0) scale(1);} 50%{transform:translate(-50px,40px) scale(1.15);} }
        @keyframes orbFloat3 { 0%,100%{transform:translate(0,0) scale(1);} 50%{transform:translate(30px,50px) scale(0.95);} }
        :root {
            --bg: #030a14;
            --bg2: #071428;
            --panel: rgba(8, 18, 38, 0.82);
            --panel-strong: rgba(6, 14, 30, 0.94);
            --line: rgba(120, 160, 220, 0.12);
            --text: #e8f0ff;
            --muted: #8ba3c4;
            --accent: #6ee7b7;
            --accent-soft: rgba(110, 231, 183, 0.1);
            --gold: #fbbf24;
            --danger: #fb7185;
            --success: #6ee7b7;
            --neutral: #fde68a;
            --purple: #a78bfa;
            --blue: #60a5fa;
        }
        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            scroll-behavior: smooth;
        }
        .stApp {
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
            position: relative;
            overflow-x: hidden;
        }
        .stApp::before, .stApp::after {
            content: '';
            position: fixed;
            border-radius: 50%;
            filter: blur(100px);
            z-index: 0;
            pointer-events: none;
        }
        .stApp::before {
            width: 600px; height: 600px;
            top: -10%; left: -5%;
            background: radial-gradient(circle, rgba(110,231,183,0.12), transparent 70%);
            animation: orbFloat1 20s ease-in-out infinite;
        }
        .stApp::after {
            width: 500px; height: 500px;
            bottom: -10%; right: -5%;
            background: radial-gradient(circle, rgba(167,139,250,0.1), transparent 70%);
            animation: orbFloat2 25s ease-in-out infinite;
        }
        .stApp > * { position: relative; z-index: 1; }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(6,14,30,0.98) 0%, rgba(8,18,38,0.96) 100%);
            border-right: 1px solid var(--line);
            backdrop-filter: blur(20px);
        }
        [data-testid="stSidebar"] * {
            color: var(--text);
        }
        [data-testid="stTabs"] [data-baseweb="tab-list"] {
            gap: 0;
            background: rgba(8,18,38,0.6);
            border-radius: 16px;
            padding: 4px;
            border: 1px solid var(--line);
        }
        [data-testid="stTabs"] button[data-baseweb="tab"] {
            border-radius: 12px !important;
            font-weight: 600 !important;
            font-size: 0.82rem !important;
            padding: 0.45rem 0.8rem !important;
            transition: all 0.2s ease !important;
        }
        [data-testid="stTabs"] button[aria-selected="true"] {
            background: rgba(110,231,183,0.12) !important;
            border: 1px solid rgba(110,231,183,0.25) !important;
        }
        button[data-testid="stBaseButton-primary"] {
            background: linear-gradient(135deg, rgba(110,231,183,0.2), rgba(96,165,250,0.2)) !important;
            border: 1px solid rgba(110,231,183,0.3) !important;
            border-radius: 14px !important;
            font-weight: 700 !important;
            transition: all 0.25s ease !important;
        }
        button[data-testid="stBaseButton-primary"]:hover {
            transform: translateY(-1px) !important;
            box-shadow: 0 8px 25px rgba(110,231,183,0.15) !important;
        }
        button[data-testid="stBaseButton-secondary"] {
            border-radius: 12px !important;
            border: 1px solid var(--line) !important;
            transition: all 0.2s ease !important;
        }
        button[data-testid="stBaseButton-secondary"]:hover {
            border-color: rgba(110,231,183,0.3) !important;
            background: rgba(110,231,183,0.06) !important;
        }
        .hero-shell {
            padding: 1.8rem 2rem;
            border-radius: 28px;
            border: 1px solid rgba(110,231,183,0.15);
            background:
                linear-gradient(135deg, rgba(8,24,50,0.95), rgba(4,12,28,0.92)),
                radial-gradient(circle at top right, rgba(251,191,36,0.12), transparent 35%),
                radial-gradient(circle at bottom left, rgba(110,231,183,0.08), transparent 40%);
            box-shadow: 0 24px 80px rgba(0,0,0,0.4), 0 0 60px rgba(110,231,183,0.04);
            overflow: hidden;
            position: relative;
        }
        .hero-shell::before {
            content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
            background: linear-gradient(90deg, transparent, var(--accent), var(--purple), var(--blue), transparent);
            opacity: 0.6;
        }
        .hero-grid {
            display: grid;
            grid-template-columns: 1.4fr 0.9fr;
            gap: 1rem;
            align-items: stretch;
        }
        .hero-title {
            font-size: 2.8rem;
            line-height: 1.05;
            margin: 0 0 0.7rem 0;
            letter-spacing: -0.04em;
            font-weight: 900;
            background: linear-gradient(135deg, #ffffff 0%, #6ee7b7 40%, #60a5fa 70%, #a78bfa 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        .hero-copy {
            color: var(--muted);
            font-size: 1.02rem;
            line-height: 1.7;
            margin-bottom: 0.9rem;
        }
        .hero-badges {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin-top: 0.75rem;
        }
        .hero-badge, .chip, .status-pill {
            display: inline-block;
            padding: 0.3rem 0.75rem;
            border-radius: 999px;
            border: 1px solid rgba(110,231,183,0.18);
            background: rgba(110,231,183,0.08);
            color: #d1fae5;
            font-size: 0.78rem;
            font-weight: 700;
            backdrop-filter: blur(4px);
            transition: all 0.2s ease;
        }
        .hero-badge:hover, .chip:hover {
            background: rgba(110,231,183,0.15);
            border-color: rgba(110,231,183,0.35);
            transform: translateY(-1px);
        }
        .status-done {
            background: rgba(74, 222, 128, 0.14);
            color: #ccffd9;
            border-color: rgba(74, 222, 128, 0.24);
        }
        .status-overdue {
            background: rgba(255, 141, 141, 0.13);
            color: #ffd6d6;
            border-color: rgba(255, 141, 141, 0.26);
        }
        .status-today {
            background: rgba(255, 229, 154, 0.12);
            color: #fff0ba;
            border-color: rgba(255, 229, 154, 0.26);
        }
        .hero-side {
            padding: 1rem 1.05rem;
            border-radius: 22px;
            border: 1px solid var(--line);
            background: rgba(8, 19, 37, 0.72);
        }
        .metric-card, .surface-card, .topic-card, .project-card, .planner-card, .history-card, .tip-card {
            border: 1px solid var(--line);
            background: var(--panel);
            border-radius: 20px;
            padding: 1rem 1.1rem;
            backdrop-filter: blur(12px);
            transition: all 0.3s ease;
        }
        .metric-card:hover, .surface-card:hover, .topic-card:hover, .project-card:hover, .tip-card:hover {
            border-color: rgba(110,231,183,0.2);
            transform: translateY(-2px);
            box-shadow: 0 12px 40px rgba(0,0,0,0.2), 0 0 20px rgba(110,231,183,0.04);
        }
        .surface-card {
            background: linear-gradient(180deg, rgba(8,20,42,0.88), rgba(6,16,34,0.85));
        }
        .planner-card {
            background: linear-gradient(180deg, rgba(10,24,48,0.94), rgba(7,18,36,0.9));
        }
        .metric-card h3, .surface-card h3, .topic-card h3, .project-card h3, .planner-card h3, .history-card h3, .tip-card h3 {
            margin: 0 0 0.35rem 0;
            color: white;
        }
        .mini-label {
            color: var(--muted);
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.35rem;
        }
        .muted {
            color: var(--muted);
        }
        .big-score {
            font-size: 2rem;
            font-weight: 800;
            margin: 0.2rem 0 0 0;
        }
        .score-positive {
            color: var(--success);
            font-weight: 800;
        }
        .score-negative {
            color: var(--danger);
            font-weight: 800;
        }
        .score-neutral {
            color: var(--neutral);
            font-weight: 800;
        }
        .section-kicker {
            color: var(--gold);
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.35rem;
        }
        .list-tight p {
            margin-bottom: 0.25rem;
        }
        .streamlit-expanderHeader {
            font-weight: 700;
        }
        div[data-testid="stDataFrame"] {
            border-radius: 18px;
            overflow: hidden;
            border: 1px solid var(--line);
        }
        button[kind="primary"] {
            border-radius: 14px;
        }
        @keyframes xpGlow {
            0%, 100% { box-shadow: 0 0 8px rgba(88,214,197,0.3); }
            50% { box-shadow: 0 0 20px rgba(88,214,197,0.6); }
        }
        @keyframes fireFlicker {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.15); }
        }
        @keyframes shimmer {
            0% { background-position: -200% center; }
            100% { background-position: 200% center; }
        }
        @keyframes popIn {
            0% { transform: scale(0); opacity: 0; }
            70% { transform: scale(1.15); }
            100% { transform: scale(1); opacity: 1; }
        }
        .xp-bar-outer {
            background: rgba(148,163,184,0.15);
            border-radius: 12px;
            height: 22px;
            overflow: hidden;
            border: 1px solid var(--line);
            position: relative;
        }
        .xp-bar-inner {
            height: 100%;
            border-radius: 12px;
            background: linear-gradient(90deg, #6ee7b7, #60a5fa, #a78bfa, #6ee7b7);
            background-size: 300% 100%;
            animation: shimmer 4s ease infinite, xpGlow 2s ease-in-out infinite;
            transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
        }
        .xp-bar-text {
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            display: flex; align-items: center; justify-content: center;
            font-size: 0.72rem; font-weight: 800; color: white;
            text-shadow: 0 1px 3px rgba(0,0,0,0.5);
        }
        .level-badge {
            display: inline-flex; align-items: center; gap: 0.4rem;
            padding: 0.35rem 0.85rem;
            border-radius: 999px;
            font-weight: 800; font-size: 0.85rem;
            animation: popIn 0.4s ease;
        }
        .streak-fire {
            display: inline-block;
            animation: fireFlicker 0.8s ease-in-out infinite;
            font-size: 1.6rem;
        }
        .challenge-card {
            border: 1px solid var(--line);
            background: linear-gradient(135deg, rgba(8,22,48,0.92), rgba(4,14,32,0.88));
            border-radius: 18px;
            padding: 1rem 1.1rem;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }
        .challenge-card::after {
            content: ''; position: absolute; inset: 0; border-radius: 18px;
            background: linear-gradient(135deg, rgba(110,231,183,0.05), transparent);
            opacity: 0; transition: opacity 0.3s;
        }
        .challenge-card:hover {
            transform: translateY(-3px);
            border-color: rgba(110,231,183,0.35);
            box-shadow: 0 12px 35px rgba(0,0,0,0.25), 0 0 15px rgba(110,231,183,0.06);
        }
        .challenge-card:hover::after { opacity: 1; }
        .challenge-done {
            border-color: rgba(110,231,183,0.25);
            background: linear-gradient(135deg, rgba(6,30,22,0.92), rgba(4,20,16,0.88));
        }
        .heatmap-cell {
            width: 14px; height: 14px;
            border-radius: 3px;
            display: inline-block;
            margin: 1px;
        }
        .heat-0 { background: rgba(120,160,220,0.06); }
        .heat-1 { background: rgba(110,231,183,0.2); }
        .heat-2 { background: rgba(110,231,183,0.4); }
        .heat-3 { background: rgba(110,231,183,0.65); }
        .heat-4 { background: #6ee7b7; box-shadow: 0 0 6px rgba(110,231,183,0.3); }
        .quote-block {
            border-left: 3px solid;
            border-image: linear-gradient(180deg, var(--gold), var(--accent)) 1;
            padding: 0.6rem 1rem;
            margin: 0.6rem 0;
            font-style: italic;
            color: var(--muted);
            background: rgba(251,191,36,0.03);
            border-radius: 0 12px 12px 0;
        }
        .comeback-banner {
            padding: 0.8rem 1.2rem;
            border-radius: 16px;
            border: 1px solid rgba(255,191,105,0.3);
            background: linear-gradient(90deg, rgba(255,191,105,0.1), rgba(255,141,141,0.08));
            margin-bottom: 1rem;
            text-align: center;
        }
        .badge-gallery {
            display: flex; flex-wrap: wrap; gap: 0.5rem;
        }
        .badge-item {
            padding: 0.4rem 0.8rem;
            border-radius: 14px;
            border: 1px solid rgba(88,214,197,0.2);
            background: rgba(88,214,197,0.08);
            font-size: 0.82rem; font-weight: 700;
            animation: popIn 0.3s ease;
        }
        .badge-locked {
            opacity: 0.35; filter: grayscale(0.8);
            border-color: rgba(148,163,184,0.15);
            background: rgba(148,163,184,0.06);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def load_progress_data() -> dict:
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {
        "completed_topics": {},
        "daily_plan": [],
        "skill_scores": {},
        "learner_notes": "",
        "xp": 0,
        "challenges_done": {},
        "last_visit": "",
        "pomodoro_count": 0,
        "profile_name": "",
        "profile_avatar": "🧑‍💻",
        "bookmarks": [],
    }


def save_progress_data() -> None:
    payload = {
        "completed_topics": st.session_state.completed_topics,
        "daily_plan": st.session_state.daily_plan,
        "skill_scores": st.session_state.skill_scores,
        "learner_notes": st.session_state.learner_notes,
        "xp": st.session_state.xp,
        "challenges_done": st.session_state.challenges_done,
        "last_visit": st.session_state.last_visit,
        "pomodoro_count": st.session_state.pomodoro_count,
        "profile_name": st.session_state.profile_name,
        "profile_avatar": st.session_state.profile_avatar,
        "bookmarks": st.session_state.bookmarks,
    }
    DATA_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def init_state() -> None:
    payload = load_progress_data()
    st.session_state.setdefault("completed_topics", payload.get("completed_topics", {}))
    st.session_state.setdefault("daily_plan", payload.get("daily_plan", []))
    st.session_state.setdefault("skill_scores", payload.get("skill_scores", {}))
    st.session_state.setdefault("learner_notes", payload.get("learner_notes", ""))
    st.session_state.setdefault("xp", payload.get("xp", 0))
    st.session_state.setdefault("challenges_done", payload.get("challenges_done", {}))
    st.session_state.setdefault("last_visit", payload.get("last_visit", ""))
    st.session_state.setdefault("pomodoro_count", payload.get("pomodoro_count", 0))
    st.session_state.setdefault("profile_name", payload.get("profile_name", ""))
    st.session_state.setdefault("profile_avatar", payload.get("profile_avatar", "🧑‍💻"))
    st.session_state.setdefault("bookmarks", payload.get("bookmarks", []))
    st.session_state.setdefault("show_confetti", False)
    # Update last visit
    prev_visit = st.session_state.last_visit
    st.session_state.last_visit = TODAY
    if prev_visit and prev_visit != TODAY:
        save_progress_data()
    st.session_state.setdefault("prev_visit", prev_visit)


def get_level_info(xp: int) -> dict:
    result = LEVEL_THRESHOLDS[0]
    for entry in LEVEL_THRESHOLDS:
        if xp >= entry["xp"]:
            result = entry
        else:
            break
    return result


def get_next_level_info(xp: int) -> dict | None:
    for entry in LEVEL_THRESHOLDS:
        if xp < entry["xp"]:
            return entry
    return None


def add_xp(amount: int, reason: str = "") -> None:
    old_level = get_level_info(st.session_state.xp)["level"]
    st.session_state.xp += amount
    new_level = get_level_info(st.session_state.xp)["level"]
    save_progress_data()
    if new_level > old_level:
        st.session_state.show_confetti = True
        st.toast(f"🎉 LEVEL UP! You are now **Level {new_level}: {get_level_info(st.session_state.xp)['title']}**!")
    if reason:
        st.toast(f"+{amount} XP — {reason}")


def get_daily_quote() -> dict:
    day_seed = int(hashlib.md5(TODAY.encode()).hexdigest(), 16)
    return MOTIVATIONAL_QUOTES[day_seed % len(MOTIVATIONAL_QUOTES)]


def get_todays_challenges() -> list[dict]:
    day_seed = int(hashlib.md5(TODAY.encode()).hexdigest(), 16)
    rng = random.Random(day_seed)
    return rng.sample(DAILY_CHALLENGES, min(5, len(DAILY_CHALLENGES)))


def complete_challenge(challenge_id: str) -> None:
    done = dict(st.session_state.challenges_done)
    today_list = done.get(TODAY, [])
    if challenge_id not in today_list:
        today_list.append(challenge_id)
        done[TODAY] = today_list
        st.session_state.challenges_done = done
        ch = next((c for c in DAILY_CHALLENGES if c["id"] == challenge_id), None)
        xp_amount = ch["xp"] if ch else 40
        streak = get_streak()
        multiplier = 1 + min(streak, 10) * 0.1
        final_xp = int(xp_amount * multiplier)
        add_xp(final_xp, f"{ch['title'] if ch else 'Challenge'} (x{multiplier:.1f} streak bonus)")


def get_comeback_message() -> str | None:
    prev = st.session_state.get("prev_visit", "")
    if not prev:
        return None
    try:
        days_away = (date.fromisoformat(TODAY) - date.fromisoformat(prev)).days
    except ValueError:
        return None
    if days_away <= 1:
        return None
    if days_away <= 3:
        return f"Welcome back! You were away for {days_away} days. Let's pick up where you left off 💪"
    if days_away <= 7:
        return f"You've been away for {days_away} days. No worries — every comeback starts with one session 🔥"
    return f"It's been {days_away} days since your last visit. Today is your fresh start. Let's go! 🚀"


def inject_confetti() -> None:
    if st.session_state.get("show_confetti"):
        st.session_state.show_confetti = False
        components.html(
            """
            <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.5.1/dist/confetti.browser.min.js"></script>
            <script>
            setTimeout(function() {
                confetti({particleCount: 150, spread: 80, origin: {y: 0.6}});
                setTimeout(function() {
                    confetti({particleCount: 80, spread: 60, origin: {y: 0.7, x: 0.3}});
                }, 300);
                setTimeout(function() {
                    confetti({particleCount: 80, spread: 60, origin: {y: 0.7, x: 0.7}});
                }, 500);
            }, 200);
            </script>
            """,
            height=0,
        )


def get_day_entry(day: str) -> dict | None:
    for entry in st.session_state.daily_plan:
        if entry["date"] == day:
            return entry
    return None


def upsert_day_entry(day: str, topic_id: str, tasks: list[str]) -> None:
    entry = get_day_entry(day)
    if entry:
        entry["topic_id"] = topic_id
        entry["tasks"] = tasks
    else:
        st.session_state.daily_plan.append(
            {
                "date": day,
                "topic_id": topic_id,
                "tasks": tasks,
                "status": "planned",
                "completion_note": "",
            }
        )
    save_progress_data()


def update_day_status(day: str, status: str, note: str = "") -> None:
    entry = get_day_entry(day)
    if entry:
        entry["status"] = status
        entry["completion_note"] = note
        save_progress_data()


def toggle_topic(topic_id: str) -> None:
    completed = dict(st.session_state.completed_topics)
    if topic_id in completed:
        completed.pop(topic_id, None)
    else:
        completed[topic_id] = TODAY
    st.session_state.completed_topics = completed
    save_progress_data()


def inject_auto_rollover(selected_day: str, follow_today: bool) -> None:
    if not follow_today:
        return
    components.html(
        f"""
        <script>
        const selectedDay = "{selected_day}";
        const now = new Date();
        const yyyy = now.getFullYear();
        const mm = String(now.getMonth() + 1).padStart(2, "0");
        const dd = String(now.getDate()).padStart(2, "0");
        const currentDay = `${{yyyy}}-${{mm}}-${{dd}}`;
        const nextMidnight = new Date(now);
        nextMidnight.setHours(24, 0, 5, 0);
        const delay = Math.max(15000, nextMidnight.getTime() - now.getTime());
        if (selectedDay === currentDay) {{
            setTimeout(() => window.parent.location.reload(), delay);
        }}
        </script>
        """,
        height=0,
        width=0,
    )


def get_topic_by_id(topic_id: str) -> dict | None:
    for topic in ROADMAP:
        if topic["id"] == topic_id:
            return topic
    return None


def get_topic_title(topic_id: str) -> str:
    topic = get_topic_by_id(topic_id)
    return topic["title"] if topic else topic_id


def get_next_topic() -> dict:
    for topic in ROADMAP:
        if topic["id"] not in st.session_state.completed_topics:
            return topic
    return ROADMAP[-1]


def get_day_points(entry: dict) -> int:
    if entry["status"] == "completed":
        return 10
    if entry["status"] in {"planned", "started"} and entry["date"] < TODAY:
        return -5
    return 0


def get_day_badge(entry: dict | None, selected_day: str) -> tuple[str, str]:
    if entry is None:
        return "Not planned", "status-today"
    if entry["status"] == "completed":
        return "Completed", "status-done"
    if entry["date"] < TODAY:
        return "Overdue", "status-overdue"
    if selected_day == TODAY:
        return "Today", "status-today"
    return entry["status"].title(), "status-today"


def calculate_score() -> tuple[int, int, int]:
    positive = 0
    negative = 0
    for entry in st.session_state.daily_plan:
        if entry["status"] == "completed":
            positive += 10
        elif entry["status"] in {"planned", "started"} and entry["date"] < TODAY:
            negative += 5
    return positive - negative, positive, negative


def get_streak() -> int:
    completed_days = sorted(entry["date"] for entry in st.session_state.daily_plan if entry["status"] == "completed")
    if not completed_days:
        return 0
    streak = 0
    previous = None
    for day_str in completed_days:
        current = date.fromisoformat(day_str)
        if previous is None or (current - previous).days == 1:
            streak += 1
        elif (current - previous).days > 1:
            streak = 1
        previous = current
    return streak


def get_stage_progress() -> pd.DataFrame:
    rows = []
    for stage in ["Beginner", "Intermediate", "Professional"]:
        stage_topics = [topic for topic in ROADMAP if topic["stage"] == stage]
        completed = sum(1 for topic in stage_topics if topic["id"] in st.session_state.completed_topics)
        rows.append(
            {
                "Stage": stage,
                "Completed": completed,
                "Remaining": len(stage_topics) - completed,
            }
        )
    return pd.DataFrame(rows)


def get_resource_library() -> pd.DataFrame:
    rows = []
    for topic in ROADMAP:
        for resource in topic["resources"]:
            rows.append(
                {
                    "Topic": topic["title"],
                    "Stage": topic["stage"],
                    "Kind": resource["kind"].title(),
                    "Label": resource["label"],
                    "URL": resource["url"],
                }
            )
        for practice in topic["practice"]:
            rows.append(
                {
                    "Topic": topic["title"],
                    "Stage": topic["stage"],
                    "Kind": "Practice",
                    "Label": practice["label"],
                    "URL": practice["url"],
                }
            )
    return pd.DataFrame(rows)


def get_achievement_badges() -> list[str]:
    badges = []
    total_score, _, _ = calculate_score()
    streak = get_streak()
    completed = len(st.session_state.completed_topics)
    if completed >= 1:
        badges.append("First Win")
    if completed >= 3:
        badges.append("Momentum Builder")
    if streak >= 3:
        badges.append("3-Day Streak")
    if streak >= 7:
        badges.append("Week Warrior")
    if total_score >= 50:
        badges.append("Positive Score Zone")
    if all(topic["id"] in st.session_state.completed_topics for topic in ROADMAP if topic["stage"] == "Beginner"):
        badges.append("Beginner Path Cleared")
    return badges


def render_sidebar() -> tuple[str, str, bool, int, str, bool]:
    st.sidebar.markdown(
        """
        <div style="text-align:center; margin-bottom:0.5rem;">
            <div style="font-size:1.6rem; font-weight:900; letter-spacing:-0.03em; color:white;">🔥 DataForge</div>
            <div style="font-size:0.72rem; color:var(--muted); letter-spacing:0.05em;">FORGE YOUR DATA ENGINEERING CAREER</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Profile
    avatars = ["🧑‍💻", "👨‍💻", "👩‍💻", "🧑‍🚀", "🧙", "🦸", "🧑‍🏫", "🧑‍🔬", "👾", "🤖"]
    with st.sidebar.expander("👤 Your Profile", expanded=False):
        name = st.text_input("Your name", value=st.session_state.profile_name, placeholder="Engineer")
        avatar = st.selectbox("Avatar", avatars, index=avatars.index(st.session_state.profile_avatar) if st.session_state.profile_avatar in avatars else 0)
        if name != st.session_state.profile_name or avatar != st.session_state.profile_avatar:
            st.session_state.profile_name = name
            st.session_state.profile_avatar = avatar
            save_progress_data()

    display_name = st.session_state.profile_name or "Engineer"

    # Level display
    level_info = get_level_info(st.session_state.xp)
    next_level = get_next_level_info(st.session_state.xp)
    if next_level:
        xp_in_level = st.session_state.xp - level_info["xp"]
        xp_needed = next_level["xp"] - level_info["xp"]
        pct = min(100, int(100 * xp_in_level / max(xp_needed, 1)))
    else:
        pct = 100
    st.sidebar.markdown(
        f"""
        <div style="text-align:center; margin-bottom:0.8rem;">
            <span class="level-badge" style="background:{level_info['color']}22; border:1px solid {level_info['color']}55; color:{level_info['color']};">
                {level_info['icon']} Lv.{level_info['level']} {level_info['title']}
            </span>
            <div style="margin-top:0.5rem;">
                <div class="xp-bar-outer">
                    <div class="xp-bar-inner" style="width:{pct}%;"></div>
                    <div class="xp-bar-text">{st.session_state.xp} XP{f" / {next_level['xp']}" if next_level else ' MAX'}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    stage = st.sidebar.selectbox("Focus stage", ["All", "Beginner", "Intermediate", "Professional"])
    search = st.sidebar.text_input("Search topics", placeholder="SQL, Docker, Airflow...")
    beginner_mode = st.sidebar.toggle("Beginner guidance mode", value=True)
    weekly_hours = st.sidebar.slider("Study hours per week", min_value=3, max_value=25, value=8)
    follow_today = st.sidebar.toggle("Follow today's date automatically", value=True)
    if follow_today:
        selected_day = TODAY
        st.sidebar.caption(f"Tracking date: `{selected_day}`")
    else:
        selected_day = st.sidebar.date_input("Learning day", value=date.today()).isoformat()

    completed_ratio = len(st.session_state.completed_topics) / max(len(ROADMAP), 1)
    st.sidebar.progress(completed_ratio)

    # Streak multiplier info
    streak = get_streak()
    multiplier = 1 + min(streak, 10) * 0.1
    st.sidebar.markdown(
        f"""<div style="text-align:center; margin:0.3rem 0;">
            <span class="streak-fire">{'🔥' if streak > 0 else '❄️'}</span>
            <span style="font-weight:800; color:{'var(--gold)' if streak > 0 else 'var(--muted)'};"> {streak} day streak</span>
            {'<br><span style="font-size:0.78rem; color:var(--accent);">x' + f'{multiplier:.1f}' + ' XP multiplier active!</span>' if streak > 1 else ''}
        </div>""",
        unsafe_allow_html=True,
    )

    next_topic = get_next_topic()
    st.sidebar.markdown("### Next up")
    st.sidebar.write(f"**{next_topic['title']}**")
    st.sidebar.caption(next_topic["summary"])

    st.sidebar.markdown("### Quick links")
    st.sidebar.link_button("Kaggle datasets", "https://www.kaggle.com/datasets", use_container_width=True)
    st.sidebar.link_button("SQLBolt", "https://sqlbolt.com/", use_container_width=True)
    st.sidebar.link_button("Airflow docs", "https://airflow.apache.org/docs/", use_container_width=True)
    st.sidebar.link_button("dbt Learn", "https://learn.getdbt.com/courses/dbt-fundamentals", use_container_width=True)
    return stage, search, beginner_mode, weekly_hours, selected_day, follow_today


def render_hero(progress_pct: int, selected_day: str) -> None:
    total_score, positive_score, negative_score = calculate_score()
    streak = get_streak()
    next_topic = get_next_topic()
    badges = get_achievement_badges()
    score_class = "score-positive" if total_score > 0 else "score-negative" if total_score < 0 else "score-neutral"
    level_info = get_level_info(st.session_state.xp)
    quote = get_daily_quote()
    streak_fire = ''.join(['🔥'] * min(streak, 5)) if streak > 0 else '❄️'
    multiplier = 1 + min(streak, 10) * 0.1

    # Comeback banner
    comeback = get_comeback_message()
    if comeback:
        st.markdown(f'<div class="comeback-banner"><strong>{comeback}</strong></div>', unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="hero-shell">
            <div class="hero-grid">
                <div>
                    <div class="section-kicker">{level_info['icon']} Level {level_info['level']}: {level_info['title']} • {st.session_state.xp} XP</div>
                    <h1 class="hero-title">🔥 DataForge</h1>
                    <div class="quote-block">
                        "{quote['quote']}" — <strong>{quote['author']}</strong>
                    </div>
                    <div class="hero-badges">
                        <span class="hero-badge">Today: {selected_day}</span>
                        <span class="hero-badge">Next: {next_topic["title"]}</span>
                        <span class="hero-badge">{progress_pct}% complete</span>
                        <span class="hero-badge">x{multiplier:.1f} XP multiplier</span>
                    </div>
                </div>
                <div class="hero-side">
                    <div class="mini-label">Live performance</div>
                    <div class="big-score {score_class}">{total_score:+d} points</div>
                    <div class="muted">Completed: +{positive_score} | Missed: -{negative_score}</div>
                    <div style="height: 0.8rem;"></div>
                    <div class="mini-label">Current streak</div>
                    <h3><span class="streak-fire">{streak_fire}</span> {streak} day{"s" if streak != 1 else ""}</h3>
                    <div class="muted">{'Streak = higher XP multiplier on everything!' if streak > 0 else 'Complete today to start a streak!'}</div>
                    <div style="height: 0.9rem;"></div>
                    <div class="mini-label">Badges ({len(badges)})</div>
                    <div class="hero-badges">
                        {''.join(f'<span class="hero-badge">{badge}</span>' for badge in (badges or ["Start today"]) )}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(6)
    metric_items = [
        ("Level", f"{level_info['level']}"),
        ("Total XP", st.session_state.xp),
        ("Roadmap", f"{len(st.session_state.completed_topics)}/{len(ROADMAP)}"),
        ("Streak", f"{streak}{'🔥' if streak > 0 else ''}"),
        ("Challenges Today", f"{len(st.session_state.challenges_done.get(TODAY, []))}/5"),
        ("Pomodoros", st.session_state.pomodoro_count),
    ]
    for col, (label, value) in zip(cols, metric_items):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="mini-label">{label}</div>
                    <h3>{value}</h3>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_dashboard(selected_day: str) -> None:
    st.subheader("Command Center")
    entry = get_day_entry(selected_day)
    next_topic = get_next_topic()
    day_badge, badge_class = get_day_badge(entry, selected_day)
    resource_df = get_resource_library()
    stage_df = get_stage_progress()

    left, center, right = st.columns([1.1, 1.1, 0.9])
    with left:
        current_topic = get_topic_by_id(entry["topic_id"]) if entry else next_topic
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="section-kicker">Today's focus</div>
                <div class="status-pill {badge_class}">{day_badge}</div>
                <h3>{current_topic["title"]}</h3>
                <p class="muted">{current_topic["summary"]}</p>
                <p><strong>Stage:</strong> {current_topic["stage"]}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        primary_links = current_topic["resources"][:2] + current_topic["practice"][:1]
        for item in primary_links:
            st.link_button(item["label"], item["url"], use_container_width=True)

    with center:
        chart_df = stage_df.melt("Stage", var_name="Type", value_name="Count")
        chart = (
            alt.Chart(chart_df)
            .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
            .encode(
                x=alt.X("Stage:N", axis=alt.Axis(labelColor="#edf4ff", title=None)),
                y=alt.Y("Count:Q", axis=alt.Axis(labelColor="#9ab0ca", title=None)),
                color=alt.Color(
                    "Type:N",
                    scale=alt.Scale(range=["#58d6c5", "#ffbf69"]),
                    legend=alt.Legend(labelColor="#edf4ff", titleColor="#edf4ff"),
                ),
                tooltip=["Stage", "Type", "Count"],
            )
            .properties(height=260)
        )
        st.markdown(
            """
            <div class="surface-card">
                <div class="section-kicker">Stage progress</div>
                <h3>How far you are in each layer</h3>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.altair_chart(chart, use_container_width=True)

    with right:
        unfinished = [
            item for item in st.session_state.daily_plan if item["status"] in {"planned", "started"} and item["date"] < TODAY
        ]
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="section-kicker">Momentum insight</div>
                <h3>{len(unfinished)} overdue day{"s" if len(unfinished) != 1 else ""}</h3>
                <p class="muted">Close overdue items first to protect score and rebuild trust in your schedule.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        top_resources = resource_df.head(4)
        for _, row in top_resources.iterrows():
            st.link_button(f"{row['Kind']}: {row['Label']}", row["URL"], use_container_width=True)


def render_beginner_hub(weekly_hours: int, selected_day: str) -> None:
    next_topic = get_next_topic()
    daily_minutes = max(25, round((weekly_hours * 60) / 5))
    day_entry = get_day_entry(selected_day)
    badge_label, badge_class = get_day_badge(day_entry, selected_day)

    st.subheader("Beginner Mission Control")
    col1, col2 = st.columns([1.2, 1.0])
    with col1:
        st.markdown(
            f"""
            <div class="planner-card">
                <div class="status-pill {badge_class}">{badge_label}</div>
                <h3>Your mission for {selected_day}</h3>
                <p><strong>Recommended time:</strong> {daily_minutes} minutes</p>
                <p><strong>Suggested next topic:</strong> {next_topic["title"]}</p>
                <p class="muted">A good beginner day is simple: understand one idea, practice one idea, and write one note in your own words.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("1. Open one free video or official doc section.")
        st.write("2. Spend 15-20 minutes understanding the concept.")
        st.write("3. Spend 15-25 minutes on one hands-on exercise.")
        st.write("4. Write one note about what clicked or what blocked you.")
        st.write("5. Mark the day complete only after you actually practiced.")

    with col2:
        st.markdown(
            """
            <div class="surface-card">
                <div class="section-kicker">Fastest path to employable</div>
                <h3>Start here first</h3>
                <p class="muted">Python -> SQL -> PostgreSQL -> Git -> Data modeling -> dbt or Airflow</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        notes_value = st.text_area(
            "Learning notes",
            value=st.session_state.learner_notes,
            height=175,
            placeholder="Write what ETL means, what you practiced today, or one concept you still need to revisit.",
        )
        if notes_value != st.session_state.learner_notes:
            st.session_state.learner_notes = notes_value
            save_progress_data()


def render_daily_planner(selected_day: str) -> None:
    st.subheader("Daily Planner")
    next_topic = get_next_topic()
    current_entry = get_day_entry(selected_day)
    badge_label, badge_class = get_day_badge(current_entry, selected_day)
    topic_options = {f"{topic['stage']} | {topic['title']}": topic["id"] for topic in ROADMAP}
    default_topic_id = current_entry["topic_id"] if current_entry else next_topic["id"]
    default_index = list(topic_options.values()).index(default_topic_id)

    top_left, top_right = st.columns([1.35, 0.85])
    with top_left:
        st.markdown(
            f"""
            <div class="planner-card">
                <div class="status-pill {badge_class}">{badge_label}</div>
                <h3>Plan for {selected_day}</h3>
                <p class="muted">Finish the day for +10 points. Older unfinished planned or started days become overdue and cost -5 points automatically.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top_right:
        points = get_day_points(current_entry) if current_entry else 0
        points_class = "score-positive" if points > 0 else "score-negative" if points < 0 else "score-neutral"
        st.markdown(
            f"""
            <div class="planner-card">
                <div class="mini-label">Point effect</div>
                <div class="big-score {points_class}">{points:+d}</div>
                <div class="muted">Real-time accountability</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    chosen_label = st.selectbox("Main topic for this date", list(topic_options.keys()), index=default_index)
    topic_id = topic_options[chosen_label]
    default_tasks = "\n".join(current_entry["tasks"]) if current_entry else "\n".join(
        [
            "Watch one free resource for this topic",
            "Practice one exercise or hands-on task",
            "Write one short note about what you learned",
        ]
    )
    task_col, note_col = st.columns([1.05, 0.95])
    with task_col:
        tasks_text = st.text_area("Tasks for the day, one per line", value=default_tasks, height=170)
    with note_col:
        note_text = st.text_area(
            "End-of-day note",
            value=current_entry["completion_note"] if current_entry else "",
            height=170,
            placeholder="Write what you completed or what blocked you today.",
        )
    tasks = [line.strip() for line in tasks_text.splitlines() if line.strip()]

    action_cols = st.columns(4)
    with action_cols[0]:
        if st.button("Save plan", use_container_width=True):
            upsert_day_entry(selected_day, topic_id, tasks)
            st.success("Plan saved.")
    with action_cols[1]:
        if st.button("Start day", use_container_width=True):
            upsert_day_entry(selected_day, topic_id, tasks)
            update_day_status(selected_day, "started", note_text)
            st.info("Day marked as started.")
    with action_cols[2]:
        if st.button("✅ Finish day", use_container_width=True, type="primary"):
            upsert_day_entry(selected_day, topic_id, tasks)
            update_day_status(selected_day, "completed", note_text)
            completed = dict(st.session_state.completed_topics)
            was_new_topic = topic_id not in completed
            completed[topic_id] = selected_day
            st.session_state.completed_topics = completed
            save_progress_data()
            streak = get_streak()
            multiplier = 1 + min(streak, 10) * 0.1
            add_xp(int(100 * multiplier), f"Day completed (x{multiplier:.1f})")
            if was_new_topic:
                add_xp(int(250 * multiplier), f"New topic mastered: {get_topic_title(topic_id)}")
            st.success("🎉 Great work! Your day and topic were marked complete.")
    with action_cols[3]:
        if current_entry and current_entry["status"] == "completed" and st.button("Reopen day", use_container_width=True):
            update_day_status(selected_day, "started", note_text)
            completed = dict(st.session_state.completed_topics)
            if completed.get(current_entry["topic_id"]) == selected_day:
                completed.pop(current_entry["topic_id"], None)
                st.session_state.completed_topics = completed
                save_progress_data()
            st.warning("The day was reopened and can now affect score again if left unfinished.")

    updated_entry = get_day_entry(selected_day)
    if updated_entry:
        updated_badge, updated_class = get_day_badge(updated_entry, selected_day)
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="status-pill {updated_class}">{updated_badge}</div>
                <h3>Saved status</h3>
                <p><strong>Topic:</strong> {get_topic_title(updated_entry["topic_id"])}</p>
                <p><strong>Tasks saved:</strong> {len(updated_entry["tasks"])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_daily_history() -> None:
    st.subheader("Daily History")
    if not st.session_state.daily_plan:
        st.info("No learning days saved yet. Create your first plan above.")
        return

    recent = sorted(st.session_state.daily_plan, key=lambda item: item["date"], reverse=True)[:6]
    cols = st.columns(3)
    for idx, entry in enumerate(recent):
        badge_label, badge_class = get_day_badge(entry, entry["date"])
        day_points = get_day_points(entry)
        points_class = "score-positive" if day_points > 0 else "score-negative" if day_points < 0 else "score-neutral"
        with cols[idx % 3]:
            st.markdown(
                f"""
                <div class="history-card">
                    <div class="status-pill {badge_class}">{badge_label}</div>
                    <h3>{entry["date"]}</h3>
                    <p><strong>{get_topic_title(entry["topic_id"])}</strong></p>
                    <p class="{points_class}">{day_points:+d} points</p>
                    <p class="muted">{entry["status"].title()}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.write("")

    rows = []
    for entry in sorted(st.session_state.daily_plan, key=lambda item: item["date"], reverse=True):
        rows.append(
            {
                "Date": entry["date"],
                "Topic": get_topic_title(entry["topic_id"]),
                "Status": entry["status"].title(),
                "Points": get_day_points(entry),
                "Tasks": " | ".join(entry["tasks"]),
                "Note": entry["completion_note"],
            }
        )
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)


def render_resource_explorer() -> None:
    st.subheader("Resource Explorer")
    resource_df = get_resource_library()
    col1, col2, col3 = st.columns(3)
    with col1:
        stage_filter = st.selectbox("Resource stage", ["All"] + sorted(resource_df["Stage"].unique().tolist()))
    with col2:
        kind_filter = st.selectbox("Resource type", ["All"] + sorted(resource_df["Kind"].unique().tolist()))
    with col3:
        query = st.text_input("Search resources", placeholder="Python, SQL, docs...")

    filtered = resource_df.copy()
    if stage_filter != "All":
        filtered = filtered[filtered["Stage"] == stage_filter]
    if kind_filter != "All":
        filtered = filtered[filtered["Kind"] == kind_filter]
    if query:
        mask = filtered["Label"].str.contains(query, case=False) | filtered["Topic"].str.contains(query, case=False)
        filtered = filtered[mask]

    st.caption(f"{len(filtered)} free resources available")
    for _, row in filtered.iterrows():
        with st.container():
            st.markdown(
                f"""
                <div class="surface-card">
                    <div class="chip">{row['Stage']}</div>
                    <div class="chip">{row['Kind']}</div>
                    <h3>{row['Label']}</h3>
                    <p class="muted">{row['Topic']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.link_button("Open resource", row["URL"], use_container_width=True)
            st.write("")


def render_study_scheduler(weekly_hours: int) -> None:
    st.subheader("Study Planner")
    if weekly_hours <= 6:
        template_key = "light"
    elif weekly_hours <= 12:
        template_key = "balanced"
    else:
        template_key = "intense"

    st.markdown(
        f"""
        <div class="surface-card">
            <div class="section-kicker">Template matched to your schedule</div>
            <h3>{template_key.title()} weekly rhythm</h3>
            <p class="muted">Built around {weekly_hours} study hours per week.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    for item in WEEKLY_TEMPLATES[template_key]:
        st.write(f"- {item}")

    st.markdown("### 20-Week path")
    for window, focus in WEEKLY_PLAN:
        st.markdown(
            f"""
            <div class="tip-card">
                <h3>{window}</h3>
                <p class="muted">{focus}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")


def render_beginner_playbook() -> None:
    st.subheader("Beginner Rescue Guide")
    for item in BEGINNER_PLAYBOOK:
        st.markdown(
            f"""
            <div class="tip-card">
                <h3>{item['title']}</h3>
            </div>
            """,
            unsafe_allow_html=True,
        )
        for step in item["steps"]:
            st.write(f"- {step}")
        st.write("")


def render_glossary() -> None:
    st.subheader("Glossary")
    keyword = st.text_input("Search a data engineering term", placeholder="ETL, DAG, partition...")
    filtered = GLOSSARY
    if keyword:
        needle = keyword.lower()
        filtered = [item for item in GLOSSARY if needle in item["term"].lower() or needle in item["meaning"].lower()]
    cols = st.columns(2)
    for idx, item in enumerate(filtered):
        with cols[idx % 2]:
            st.markdown(
                f"""
                <div class="tip-card">
                    <h3>{item['term']}</h3>
                    <p class="muted">{item['meaning']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.write("")


def render_quiz_zone() -> None:
    st.subheader("Quick Self-Check")
    for quiz in QUIZZES:
        st.markdown(
            f"""
            <div class="tip-card">
                <div class="section-kicker">{quiz['topic']}</div>
                <h3>{quiz['question']}</h3>
            </div>
            """,
            unsafe_allow_html=True,
        )
        answer = st.radio(
            f"Choose your answer for {quiz['topic']}",
            quiz["options"],
            key=f"quiz_{quiz['topic']}",
            label_visibility="collapsed",
        )
        if st.button(f"Check answer: {quiz['topic']}", key=f"check_{quiz['topic']}"):
            if answer == quiz["answer"]:
                st.success("Correct. Nice work.")
            else:
                st.error(f"Not quite. Correct answer: {quiz['answer']}")
            st.caption(quiz["explanation"])
        st.write("")


def render_skill_tracker() -> None:
    st.subheader("Skill Readiness Tracker")
    st.caption("Rate yourself honestly from 1 to 5. Low scores are useful because they show where the next gains are.")
    for skill, level, target in SKILL_MATRIX:
        score = st.slider(
            f"{skill} ({level})",
            min_value=1,
            max_value=5,
            value=int(st.session_state.skill_scores.get(skill, 1)),
            help=target,
            key=f"skill_{skill}",
        )
        st.session_state.skill_scores[skill] = score
    save_progress_data()

    skill_rows = [{"Skill": skill, "Score": score} for skill, score in st.session_state.skill_scores.items()]
    skill_df = pd.DataFrame(skill_rows or [{"Skill": "No skills yet", "Score": 0}])
    average = skill_df["Score"].mean() if not skill_df.empty else 0
    weak = skill_df.sort_values("Score").head(3)

    col1, col2 = st.columns([1.1, 0.9])
    with col1:
        chart = (
            alt.Chart(skill_df)
            .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
            .encode(
                x=alt.X("Skill:N", sort="-y", axis=alt.Axis(labelAngle=-20, labelColor="#edf4ff", title=None)),
                y=alt.Y("Score:Q", scale=alt.Scale(domain=[0, 5]), axis=alt.Axis(labelColor="#9ab0ca", title=None)),
                color=alt.value("#58d6c5"),
                tooltip=["Skill", "Score"],
            )
            .properties(height=300)
        )
        st.altair_chart(chart, use_container_width=True)
    with col2:
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="section-kicker">Current readiness</div>
                <h3>{average:.1f} / 5</h3>
                <p class="muted">Use the lowest scores as your next month priorities.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("### Lowest areas")
        for _, row in weak.iterrows():
            st.write(f"- {row['Skill']}: {row['Score']}/5")


def render_projects() -> None:
    st.subheader("Portfolio Projects")
    for project in PROJECTS:
        st.markdown(
            f"""
            <div class="project-card">
                <div class="chip">{project['level']}</div>
                <h3>{project['title']}</h3>
                <p><strong>Goal:</strong> {project['goal']}</p>
                <p><strong>Stack:</strong> {project['stack']}</p>
                <p class="muted"><strong>Why it matters:</strong> {project['portfolio_value']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")


def render_project_lab() -> None:
    st.subheader("Project Quality Checklist")
    st.caption("Use this on every portfolio project so your work feels more professional and more hireable.")
    cols = st.columns(2)
    half = math.ceil(len(PROJECT_CHECKLIST) / 2)
    for col, items in ((cols[0], PROJECT_CHECKLIST[:half]), (cols[1], PROJECT_CHECKLIST[half:])):
        with col:
            for item in items:
                st.checkbox(item, key=f"project_check_{item}")


def render_skills() -> None:
    st.subheader("Entry-Level Skills That Help You Get Hired")
    cols = st.columns(2)
    half = math.ceil(len(ENTRY_LEVEL_SKILLS) / 2)
    for col, items in ((cols[0], ENTRY_LEVEL_SKILLS[:half]), (cols[1], ENTRY_LEVEL_SKILLS[half:])):
        with col:
            for item in items:
                st.write(f"- {item}")

    st.subheader("Job-Ready Habits")
    for item in JOB_PREP:
        st.markdown(
            f"""
            <div class="tip-card">
                <p>{item}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")


def render_interview_prep() -> None:
    st.subheader("Interview Prep")
    st.caption("Practice speaking these ideas in your own words. The goal is clarity, not memorized scripts.")
    for item in INTERVIEW_PREP:
        with st.expander(item["question"]):
            st.write(item["answer"])


def topic_matches(topic: dict, stage: str, search: str) -> bool:
    if stage != "All" and topic["stage"] != stage:
        return False
    if not search:
        return True
    blob = " ".join(
        [
            topic["title"],
            topic["summary"],
            " ".join(topic["skills"]),
            " ".join(topic["deliverables"]),
        ]
    ).lower()
    return search.lower() in blob


def render_roadmap(stage: str, search: str) -> None:
    st.subheader("Roadmap")
    filtered = [topic for topic in ROADMAP if topic_matches(topic, stage, search)]
    if not filtered:
        st.info("No topics matched this filter. Try a broader stage or a different keyword.")
        return

    for topic in filtered:
        done = topic["id"] in st.session_state.completed_topics
        status = "Completed" if done else "In progress"
        badge_class = "status-done" if done else "status-today"
        st.markdown(
            f"""
            <div class="topic-card">
                <div class="chip">{topic['stage']}</div>
                <div class="chip">{topic['weeks']}</div>
                <div class="status-pill {badge_class}">{status}</div>
                <h3>{topic['title']}</h3>
                <p class="muted">{topic['summary']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        cols = st.columns([1.25, 1.05, 1.05, 0.8])
        with cols[0]:
            st.markdown("**Skills to build**")
            for item in topic["skills"]:
                st.write(f"- {item}")
        with cols[1]:
            st.markdown("**Deliverables**")
            for item in topic["deliverables"]:
                st.write(f"- {item}")
        with cols[2]:
            st.markdown("**Free resources**")
            for resource in topic["resources"]:
                st.link_button(resource["label"], resource["url"], use_container_width=True)
        with cols[3]:
            st.markdown("**Actions**")
            st.button(
                "Mark done" if not done else "Undo",
                key=f"done_{topic['id']}",
                on_click=toggle_topic,
                args=(topic["id"],),
                use_container_width=True,
            )
            for practice in topic["practice"]:
                st.link_button(practice["label"], practice["url"], use_container_width=True)
        st.divider()


def render_deploy_note() -> None:
    st.subheader("Launch and Access")
    st.info("This app runs locally now and is ready to deploy publicly on Streamlit Community Cloud once you push the folder to GitHub.")
    col1, col2 = st.columns(2)
    with col1:
        st.link_button("Open Streamlit Community Cloud", "https://streamlit.io/cloud", use_container_width=True)
    with col2:
        st.link_button("Open GitHub", "https://github.com/", use_container_width=True)


def render_daily_challenges() -> None:
    st.subheader("🎯 Today's Daily Challenges")
    streak = get_streak()
    multiplier = 1 + min(streak, 10) * 0.1
    st.caption(f"Complete challenges to earn XP. Your streak multiplier: **x{multiplier:.1f}**")
    challenges = get_todays_challenges()
    done_today = st.session_state.challenges_done.get(TODAY, [])
    completed_count = sum(1 for c in challenges if c["id"] in done_today)

    # Progress
    st.markdown(
        f"""
        <div class="surface-card">
            <div class="section-kicker">Daily progress</div>
            <h3>{completed_count} / {len(challenges)} challenges completed</h3>
            <div class="xp-bar-outer" style="margin-top:0.5rem;">
                <div class="xp-bar-inner" style="width:{int(100*completed_count/max(len(challenges),1))}%;"></div>
                <div class="xp-bar-text">{completed_count}/{len(challenges)}</div>
            </div>
            <p class="muted" style="margin-top:0.5rem;">{'\U0001f389 All done for today! Come back tomorrow for new challenges.' if completed_count == len(challenges) else 'Fresh challenges appear every day. Don\'t let them expire!'}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
    for idx, ch in enumerate(challenges):
        is_done = ch["id"] in done_today
        card_class = "challenge-card challenge-done" if is_done else "challenge-card"
        with cols[idx % 2]:
            st.markdown(
                f"""
                <div class="{card_class}">
                    <div style="font-size:1.4rem;">{ch['icon']}</div>
                    <h3>{'\u2705 ' if is_done else ''}{ch['title']}</h3>
                    <p class="muted">{ch['desc']}</p>
                    <p><strong>+{ch['xp']} XP</strong> {'(x' + f"{multiplier:.1f}" + ' with streak)' if multiplier > 1 else ''}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if not is_done:
                if st.button(f"Complete: {ch['title']}", key=f"ch_{ch['id']}", use_container_width=True):
                    complete_challenge(ch["id"])
                    st.rerun()
            else:
                st.success("Done!")
            st.write("")


def render_focus_timer() -> None:
    st.subheader("🍅 Focus Timer")
    st.caption("Use the Pomodoro technique: 25 minutes of focused study, then a 5 minute break.")

    col1, col2 = st.columns([1.2, 0.8])
    with col1:
        components.html(
            """
            <style>
                * { box-sizing: border-box; margin: 0; padding: 0; }
                body { background: transparent; font-family: 'Segoe UI', sans-serif; color: #edf4ff; display: flex; justify-content: center; align-items: center; min-height: 400px; }
                .timer-wrap { text-align: center; }
                .timer-ring { position: relative; width: 240px; height: 240px; margin: 0 auto 1.5rem; }
                .timer-ring svg { transform: rotate(-90deg); width: 240px; height: 240px; }
                .timer-ring circle { fill: none; stroke-width: 8; }
                .ring-bg { stroke: rgba(148,163,184,0.15); }
                .ring-fg { stroke: #58d6c5; stroke-linecap: round; transition: stroke-dashoffset 1s linear; }
                .timer-display { position: absolute; top: 50%; left: 50%; transform: translate(-50%,-50%); font-size: 3rem; font-weight: 800; letter-spacing: 2px; }
                .timer-label { font-size: 0.85rem; color: #9ab0ca; margin-top: 0.3rem; }
                .btn-row { display: flex; gap: 0.6rem; justify-content: center; margin-top: 1rem; }
                .btn { padding: 0.55rem 1.5rem; border-radius: 12px; border: 1px solid rgba(88,214,197,0.3); background: rgba(88,214,197,0.12); color: #58d6c5; font-weight: 700; font-size: 0.9rem; cursor: pointer; transition: all 0.2s; }
                .btn:hover { background: rgba(88,214,197,0.25); transform: translateY(-1px); }
                .btn-danger { border-color: rgba(255,141,141,0.3); background: rgba(255,141,141,0.1); color: #ff8d8d; }
                .sessions { margin-top: 1rem; font-size: 0.9rem; color: #9ab0ca; }
                .sessions strong { color: #58d6c5; }
            </style>
            <div class="timer-wrap">
                <div class="timer-ring">
                    <svg><circle class="ring-bg" cx="120" cy="120" r="108"/><circle class="ring-fg" id="ring" cx="120" cy="120" r="108" stroke-dasharray="678.58" stroke-dashoffset="0"/></svg>
                    <div class="timer-display" id="display">25:00</div>
                    <div class="timer-label" id="label">Focus Time</div>
                </div>
                <div class="btn-row">
                    <button class="btn" id="startBtn" onclick="startTimer()">Start</button>
                    <button class="btn" id="pauseBtn" onclick="pauseTimer()">Pause</button>
                    <button class="btn btn-danger" onclick="resetTimer()">Reset</button>
                </div>
                <div class="sessions">Sessions completed: <strong id="count">0</strong></div>
            </div>
            <script>
                const C=678.58; let total=1500, remaining=1500, interval=null, sessions=0, isBreak=false;
                function update(){const m=Math.floor(remaining/60),s=remaining%60;document.getElementById('display').textContent=String(m).padStart(2,'0')+':'+String(s).padStart(2,'0');document.getElementById('ring').style.strokeDashoffset=C*(1-remaining/total);}
                function startTimer(){if(interval)return;interval=setInterval(()=>{remaining--;update();if(remaining<=0){clearInterval(interval);interval=null;if(!isBreak){sessions++;document.getElementById('count').textContent=sessions;total=300;remaining=300;isBreak=true;document.getElementById('label').textContent='Break Time';document.getElementById('ring').style.stroke='#ffbf69';}else{total=1500;remaining=1500;isBreak=false;document.getElementById('label').textContent='Focus Time';document.getElementById('ring').style.stroke='#58d6c5';}update();}},1000);}
                function pauseTimer(){clearInterval(interval);interval=null;}
                function resetTimer(){clearInterval(interval);interval=null;total=1500;remaining=1500;isBreak=false;document.getElementById('label').textContent='Focus Time';document.getElementById('ring').style.stroke='#58d6c5';update();}
                update();
            </script>
            """,
            height=450,
        )
    with col2:
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="section-kicker">Session tracker</div>
                <h3>{st.session_state.pomodoro_count} total sessions</h3>
                <p class="muted">Each logged session = +30 XP with streak bonus.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("🍅 Log Completed Pomodoro (+30 XP)", use_container_width=True, type="primary"):
            st.session_state.pomodoro_count += 1
            streak = get_streak()
            multiplier = 1 + min(streak, 10) * 0.1
            add_xp(int(30 * multiplier), f"Pomodoro session (x{multiplier:.1f})")
            st.rerun()

        st.markdown("### 💡 Tips")
        st.write("- Work on ONE thing per session")
        st.write("- No phone, no tabs during focus")
        st.write("- After 4 sessions, take a longer break")
        st.write("- Use breaks to stretch and hydrate")


def render_achievements() -> None:
    st.subheader("🏆 Achievement Wall")

    # Badge gallery
    all_possible = [
        ("First Win", "🏅", "Complete 1 topic"),
        ("Momentum Builder", "🚀", "Complete 3 topics"),
        ("3-Day Streak", "🔥", "3 consecutive days"),
        ("Week Warrior", "⚔️", "7-day streak"),
        ("Positive Score Zone", "📊", "Score ≥ 50"),
        ("Beginner Path Cleared", "🎓", "All beginner topics"),
        ("XP Collector", "💎", "Earn 500+ XP"),
        ("Challenge Crusher", "🎯", "Complete 10 challenges"),
        ("Pomodoro Pro", "🍅", "Log 10 pomodoro sessions"),
        ("Level 5 Reached", "⭐", "Reach level 5"),
    ]
    earned = get_achievement_badges()
    # Add XP-based badges
    if st.session_state.xp >= 500:
        earned.append("XP Collector")
    total_challenges = sum(len(v) for v in st.session_state.challenges_done.values())
    if total_challenges >= 10:
        earned.append("Challenge Crusher")
    if st.session_state.pomodoro_count >= 10:
        earned.append("Pomodoro Pro")
    if get_level_info(st.session_state.xp)["level"] >= 5:
        earned.append("Level 5 Reached")

    cols = st.columns(2)
    with cols[0]:
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="section-kicker">Badges earned</div>
                <h3>{len(earned)} / {len(all_possible)}</h3>
                <div class="xp-bar-outer" style="margin-top:0.5rem;">
                    <div class="xp-bar-inner" style="width:{int(100*len(earned)/max(len(all_possible),1))}%;"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with cols[1]:
        level_info = get_level_info(st.session_state.xp)
        st.markdown(
            f"""
            <div class="surface-card">
                <div class="section-kicker">Current rank</div>
                <h3>{level_info['icon']} Level {level_info['level']}: {level_info['title']}</h3>
                <p class="muted">{st.session_state.xp} total XP earned</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### Badge Gallery")
    badge_html = '<div class="badge-gallery">'
    for name, icon, desc in all_possible:
        is_earned = name in earned
        cls = "badge-item" if is_earned else "badge-item badge-locked"
        badge_html += f'<div class="{cls}" title="{desc}">{icon} {name}</div>'
    badge_html += '</div>'
    st.markdown(badge_html, unsafe_allow_html=True)

    # Activity heatmap
    st.markdown("### Activity Heatmap (Last 90 Days)")
    activity = {}
    for entry in st.session_state.daily_plan:
        if entry["status"] == "completed":
            activity[entry["date"]] = activity.get(entry["date"], 0) + 2
    for day_str, ch_list in st.session_state.challenges_done.items():
        activity[day_str] = activity.get(day_str, 0) + len(ch_list)

    today_date = date.fromisoformat(TODAY)
    cells = []
    for i in range(89, -1, -1):
        d = (today_date - timedelta(days=i)).isoformat()
        score = activity.get(d, 0)
        level = min(4, score)
        cells.append(f'<div class="heatmap-cell heat-{level}" title="{d}: {score} activities"></div>')

    heatmap_html = '<div style="display:flex; flex-wrap:wrap; gap:2px; max-width:100%;">' + ''.join(cells) + '</div>'
    heatmap_html += '<div style="display:flex;gap:6px;margin-top:8px;align-items:center;"><span class="muted" style="font-size:0.75rem;">Less</span>'
    for i in range(5):
        heatmap_html += f'<div class="heatmap-cell heat-{i}"></div>'
    heatmap_html += '<span class="muted" style="font-size:0.75rem;">More</span></div>'
    st.markdown(heatmap_html, unsafe_allow_html=True)

    # Level progression
    st.markdown("### Level Progression")
    level_cols = st.columns(5)
    for idx, lv in enumerate(LEVEL_THRESHOLDS):
        is_current = lv["level"] == get_level_info(st.session_state.xp)["level"]
        is_reached = st.session_state.xp >= lv["xp"]
        with level_cols[idx % 5]:
            opacity = "1" if is_reached else "0.35"
            border = f"2px solid {lv['color']}" if is_current else f"1px solid {'var(--line)' if not is_reached else lv['color']}44"
            st.markdown(
                f"""
                <div style="text-align:center; padding:0.6rem; border-radius:14px; border:{border}; opacity:{opacity}; margin-bottom:0.5rem;">
                    <div style="font-size:1.4rem;">{lv['icon']}</div>
                    <div style="font-weight:800; font-size:0.8rem; color:{lv['color']};">{lv['title']}</div>
                    <div class="muted" style="font-size:0.72rem;">{lv['xp']} XP</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Progress Certificate
    render_certificate()


def render_weekly_report() -> None:
    st.subheader("📊 Weekly Report Card")
    display_name = st.session_state.profile_name or "Engineer"
    avatar = st.session_state.profile_avatar

    today_date = date.fromisoformat(TODAY)
    week_start = today_date - timedelta(days=today_date.weekday())
    week_dates = [(week_start + timedelta(days=i)).isoformat() for i in range(7)]

    days_studied = 0
    xp_this_week = 0
    challenges_this_week = 0
    topics_this_week = []
    for entry in st.session_state.daily_plan:
        if entry["date"] in week_dates and entry["status"] == "completed":
            days_studied += 1
            xp_this_week += 10
            title = get_topic_title(entry["topic_id"])
            if title not in topics_this_week:
                topics_this_week.append(title)
    for d in week_dates:
        ch_list = st.session_state.challenges_done.get(d, [])
        challenges_this_week += len(ch_list)

    # Compare with previous week
    prev_week_start = week_start - timedelta(days=7)
    prev_dates = [(prev_week_start + timedelta(days=i)).isoformat() for i in range(7)]
    prev_days = sum(1 for e in st.session_state.daily_plan if e["date"] in prev_dates and e["status"] == "completed")
    prev_challenges = sum(len(st.session_state.challenges_done.get(d, [])) for d in prev_dates)

    day_diff = days_studied - prev_days
    ch_diff = challenges_this_week - prev_challenges

    st.markdown(
        f"""
        <div class="hero-shell">
            <div style="text-align:center;">
                <div style="font-size:2.2rem;">{avatar}</div>
                <h2 style="margin:0.3rem 0;">{display_name}'s Week in Review</h2>
                <p class="muted">Week of {week_start.isoformat()} to {(week_start + timedelta(days=6)).isoformat()}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(4)
    metrics = [
        ("📅 Days Studied", days_studied, f"{'\u2191' if day_diff > 0 else '\u2193' if day_diff < 0 else '\u2194'} {abs(day_diff)} vs last week"),
        ("🎯 Challenges Done", challenges_this_week, f"{'\u2191' if ch_diff > 0 else '\u2193' if ch_diff < 0 else '\u2194'} {abs(ch_diff)} vs last week"),
        ("🏆 Total XP", st.session_state.xp, f"Level {get_level_info(st.session_state.xp)['level']}"),
        ("🔥 Streak", get_streak(), f"x{1 + min(get_streak(), 10) * 0.1:.1f} multiplier"),
    ]
    for col, (label, value, sub) in zip(cols, metrics):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="mini-label">{label}</div>
                    <h3>{value}</h3>
                    <p class="muted" style="font-size:0.78rem;">{sub}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Day-by-day breakdown
    st.markdown("### Day-by-Day")
    day_cols = st.columns(7)
    day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    for i, (day_name, day_iso) in enumerate(zip(day_names, week_dates)):
        entry = get_day_entry(day_iso)
        is_today = day_iso == TODAY
        is_future = day_iso > TODAY
        if entry and entry["status"] == "completed":
            icon, color = "✅", "var(--success)"
        elif is_future:
            icon, color = "⬜", "var(--muted)"
        elif entry:
            icon, color = "🟡", "var(--neutral)"
        else:
            icon, color = "❌", "var(--danger)"
        with day_cols[i]:
            border = "2px solid var(--accent)" if is_today else "1px solid var(--line)"
            st.markdown(
                f"""
                <div style="text-align:center; padding:0.5rem; border-radius:12px; border:{border};">
                    <div style="font-size:1.2rem;">{icon}</div>
                    <div style="font-weight:700; color:{color};">{day_name}</div>
                    <div class="muted" style="font-size:0.7rem;">{day_iso[-5:]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Smart recommendations
    if st.session_state.skill_scores:
        st.markdown("### 🧠 Smart Recommendations")
        weak_skills = sorted(st.session_state.skill_scores.items(), key=lambda x: x[1])[:3]
        for skill, score in weak_skills:
            st.markdown(
                f"""
                <div class="tip-card">
                    <h3>🎯 Focus on: {skill} (current: {score}/5)</h3>
                    <p class="muted">This is one of your weakest areas. Prioritize it this week to level up faster.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.write("")

    # Topics studied this week
    if topics_this_week:
        st.markdown("### Topics Covered")
        for t in topics_this_week:
            st.write(f"- ✅ {t}")


def render_certificate() -> None:
    st.markdown("### 🎓 Progress Certificate")
    display_name = st.session_state.profile_name or "Engineer"
    avatar = st.session_state.profile_avatar
    level_info = get_level_info(st.session_state.xp)
    completed = len(st.session_state.completed_topics)
    total = len(ROADMAP)
    pct = round(100 * completed / max(total, 1))

    st.markdown(
        f"""
        <div style="border:2px solid {level_info['color']}44; border-radius:24px; padding:2rem;
                    background:linear-gradient(135deg, rgba(13,31,56,0.95), rgba(7,15,28,0.9));
                    text-align:center; max-width:600px; margin:0 auto;">
            <div style="font-size:0.7rem; text-transform:uppercase; letter-spacing:0.12em; color:var(--gold);">🔥 DataForge Certificate of Progress</div>
            <div style="font-size:2.5rem; margin:0.5rem 0;">{avatar}</div>
            <h2 style="margin:0; color:white;">{display_name}</h2>
            <div style="margin:0.8rem 0;">
                <span class="level-badge" style="background:{level_info['color']}22; border:1px solid {level_info['color']}55; color:{level_info['color']};">
                    {level_info['icon']} Level {level_info['level']}: {level_info['title']}
                </span>
            </div>
            <div style="display:flex; justify-content:center; gap:2rem; margin:1rem 0;">
                <div><div style="font-size:1.4rem; font-weight:800; color:var(--accent);">{st.session_state.xp}</div><div class="muted">XP Earned</div></div>
                <div><div style="font-size:1.4rem; font-weight:800; color:var(--gold);">{completed}/{total}</div><div class="muted">Topics</div></div>
                <div><div style="font-size:1.4rem; font-weight:800; color:var(--success);">{pct}%</div><div class="muted">Complete</div></div>
                <div><div style="font-size:1.4rem; font-weight:800; color:var(--danger);">{get_streak()}</div><div class="muted">Streak</div></div>
            </div>
            <div class="xp-bar-outer" style="max-width:300px; margin:0.8rem auto;">
                <div class="xp-bar-inner" style="width:{pct}%;"></div>
                <div class="xp-bar-text">{pct}% Journey Complete</div>
            </div>
            <div class="muted" style="margin-top:0.6rem; font-size:0.78rem;">Generated on {TODAY} • dataforge.streamlit.app</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption("📸 Take a screenshot to share your progress!")


def main() -> None:
    inject_styles()
    init_state()
    inject_confetti()
    stage, search, beginner_mode, weekly_hours, selected_day, follow_today = render_sidebar()
    inject_auto_rollover(selected_day, follow_today)

    progress_pct = round(100 * len(st.session_state.completed_topics) / max(len(ROADMAP), 1))
    render_hero(progress_pct, selected_day)
    render_dashboard(selected_day)

    if beginner_mode:
        render_beginner_hub(weekly_hours, selected_day)

    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12, tab13, tab14 = st.tabs(
        [
            "📝 Daily Planner",
            "🎯 Daily Challenges",
            "🍅 Focus Timer",
            "📊 Weekly Report",
            "🚩 Roadmap",
            "📚 Resources",
            "🛠️ Projects",
            "💼 Job Skills",
            "📅 Study Plan",
            "📖 Glossary",
            "🧠 Quiz Zone",
            "📊 Skill Tracker",
            "🎤 Interview Prep",
            "🏆 Achievements",
        ]
    )

    with tab1:
        render_daily_planner(selected_day)
        render_daily_history()
    with tab2:
        render_daily_challenges()
    with tab3:
        render_focus_timer()
    with tab4:
        render_weekly_report()
    with tab5:
        render_roadmap(stage, search)
        if beginner_mode:
            render_beginner_playbook()
        render_deploy_note()
    with tab6:
        render_resource_explorer()
    with tab7:
        render_projects()
        render_project_lab()
    with tab8:
        render_skills()
    with tab9:
        render_study_scheduler(weekly_hours)
    with tab10:
        render_glossary()
    with tab11:
        render_quiz_zone()
    with tab12:
        render_skill_tracker()
    with tab13:
        render_interview_prep()
    with tab14:
        render_achievements()


if __name__ == "__main__":
    main()
