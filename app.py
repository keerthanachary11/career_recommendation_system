import streamlit as st
import json
import os
from recommender import get_career_recommendations

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CareerIQ – Find Your Tech Path",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        min-height: 100vh;
    }

    /* Hero */
    .hero {
        text-align: center;
        padding: 3rem 1rem 2rem 1rem;
    }
    .hero h1 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 3.2rem;
        font-weight: 700;
        color: #ffffff;
        letter-spacing: -1px;
        margin-bottom: 0.5rem;
    }
    .hero h1 span {
        background: linear-gradient(90deg, #a78bfa, #60a5fa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero p {
        font-size: 1.1rem;
        color: #a0aec0;
        max-width: 540px;
        margin: 0 auto;
        line-height: 1.7;
    }

    /* Card */
    .card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(10px);
    }
    .card h3 {
        font-family: 'Space Grotesk', sans-serif;
        color: #e2e8f0;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    /* Section label */
    .section-label {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #a78bfa;
        margin-bottom: 0.5rem;
    }

    /* Streamlit overrides */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > div {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 10px !important;
        color: #e2e8f0 !important;
    }
    .stMultiSelect > div > div {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 10px !important;
    }
    .stSlider > div { color: #e2e8f0 !important; }

    /* Labels */
    label, .stMultiSelect label, .stSelectbox label,
    .stTextInput label, .stSlider label {
        color: #cbd5e0 !important;
        font-size: 0.9rem !important;
        font-weight: 500 !important;
    }

    /* Button */
    .stButton > button {
        background: linear-gradient(90deg, #7c3aed, #2563eb) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2.5rem !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.5px !important;
        width: 100% !important;
        transition: opacity 0.2s ease !important;
        cursor: pointer !important;
    }
    .stButton > button:hover {
        opacity: 0.88 !important;
    }

    /* Result card */
    .result-card {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(167,139,250,0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
    }
    .result-card h4 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.3rem;
        color: #a78bfa;
        margin-bottom: 0.5rem;
    }
    .result-card p {
        color: #cbd5e0;
        font-size: 0.95rem;
        line-height: 1.7;
    }

    /* Badge */
    .badge {
        display: inline-block;
        background: rgba(96,165,250,0.15);
        color: #60a5fa;
        border: 1px solid rgba(96,165,250,0.3);
        border-radius: 20px;
        padding: 2px 12px;
        font-size: 0.8rem;
        font-weight: 500;
        margin: 2px;
    }

    /* Divider */
    hr { border-color: rgba(255,255,255,0.1) !important; }

    /* Hide default streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Multiselect tags */
    .stMultiSelect span[data-baseweb="tag"] {
        background: rgba(124,58,237,0.4) !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# ─── Load Career Data ────────────────────────────────────────────────────────
@st.cache_data
def load_careers():
    with open("careers_data.json", "r") as f:
        return json.load(f)

careers_data = load_careers()

# ─── All Options ─────────────────────────────────────────────────────────────
ALL_SKILLS = sorted([
    "Python", "JavaScript", "HTML", "CSS", "Java", "C++", "C#", "SQL",
    "Machine Learning", "Data Analysis", "Statistics", "Linux", "Networking",
    "Problem Solving", "Critical Thinking", "Creativity", "Communication",
    "Leadership", "Research", "Writing", "Math", "Attention to Detail",
    "UI/UX Basics", "3D Modeling Basics", "Ethical Hacking", "DevOps",
    "Cloud Basics", "Docker", "Git", "Scripting", "Cryptography Basics"
])

ALL_INTERESTS = sorted([
    "Building things", "Design", "Technology", "Creativity", "Internet",
    "Math", "Research", "Problem Solving", "Patterns", "Business Insights",
    "Security", "Puzzles", "Hacking", "Investigation", "Mobile technology",
    "App design", "Infrastructure", "Automation", "Scalability", "Art",
    "Psychology", "User behavior", "AI", "Robotics", "Future technology",
    "Data organization", "Systems", "Optimization", "Gaming", "Storytelling",
    "Animation", "Cryptocurrency", "Decentralization", "Finance", "Innovation",
    "Planning", "Teamwork", "Business", "Hardware", "Connectivity", "Writing",
    "Teaching"
])

WORK_STYLES = [
    "Collaborative – I love working with teams",
    "Independent – I prefer working alone",
    "Creative – I enjoy designing and making things",
    "Analytical – I love digging into data and problems",
    "Leadership – I enjoy managing and guiding others",
    "Research-oriented – I enjoy deep exploration of topics",
    "Fast-paced – I thrive in dynamic environments",
    "Systematic – I like structured, organized work"
]

# ─── Hero Section ────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🧭 Career<span>IQ</span></h1>
    <p>Tell us about your skills and interests — our AI will map you to the tech careers where you'll thrive.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ─── Form ────────────────────────────────────────────────────────────────────
with st.form("student_form"):

    # Personal Info
    st.markdown('<div class="section-label">👤 About You</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Your Name", placeholder="e.g. Arjun Sharma")
    with col2:
        education = st.selectbox("Current Education Level", [
            "High School",
            "Undergraduate (1st or 2nd year)",
            "Undergraduate (3rd or 4th year)",
            "Recently Graduated",
            "Postgraduate"
        ])

    st.markdown("<br>", unsafe_allow_html=True)

    # Skills
    st.markdown('<div class="section-label">🛠️ Your Skills</div>', unsafe_allow_html=True)
    selected_skills = st.multiselect(
        "Select all skills you have (even basic ones count!)",
        options=ALL_SKILLS,
        placeholder="Choose your skills..."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Interests
    st.markdown('<div class="section-label">💡 Your Interests</div>', unsafe_allow_html=True)
    selected_interests = st.multiselect(
        "What topics genuinely excite you?",
        options=ALL_INTERESTS,
        placeholder="Choose your interests..."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Work Style
    st.markdown('<div class="section-label">🖥️ Your Work Style</div>', unsafe_allow_html=True)
    selected_work_style = st.selectbox(
        "Which best describes how you like to work?",
        options=WORK_STYLES
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Experience & Preferences
    st.markdown('<div class="section-label">⚙️ Preferences</div>', unsafe_allow_html=True)
    col3, col4 = st.columns(2)
    with col3:
        experience_level = st.selectbox("Your current experience level", [
            "Complete Beginner",
            "Some basics (watched tutorials, small projects)",
            "Intermediate (built some projects)",
            "Advanced (professional experience)"
        ])
    with col4:
        salary_priority = st.selectbox("What matters most to you in a career?", [
            "High salary",
            "Job stability",
            "Creativity and innovation",
            "Making an impact",
            "Growth and learning"
        ])

    st.markdown("<br>", unsafe_allow_html=True)

    # Submit
    submitted = st.form_submit_button("🔍 Find My Career Match")

# ─── Results ─────────────────────────────────────────────────────────────────
if submitted:
    if not name.strip():
        st.warning("Please enter your name to continue.")
    elif len(selected_skills) < 2:
        st.warning("Please select at least 2 skills for a better recommendation.")
    elif len(selected_interests) < 2:
        st.warning("Please select at least 2 interests for a better recommendation.")
    else:
        st.markdown("---")
        st.markdown(f"""
        <div style="text-align:center; padding: 1rem 0;">
            <div class="section-label" style="font-size:0.9rem;">✨ Analysing your profile, {name.split()[0]}...</div>
        </div>
        """, unsafe_allow_html=True)

        # Build student profile
        student_profile = {
            "name": name,
            "education": education,
            "skills": selected_skills,
            "interests": selected_interests,
            "work_style": selected_work_style,
            "experience_level": experience_level,
            "salary_priority": salary_priority
        }

        with st.spinner("Our AI is finding your best career matches..."):
            result = get_career_recommendations(student_profile, careers_data)

        if result:
            st.markdown(f"""
            <div style="text-align:center; padding:1.5rem 0 0.5rem 0;">
                <h2 style="font-family:'Space Grotesk',sans-serif; color:#e2e8f0; font-size:1.8rem;">
                    🎯 Your Career Matches, {name.split()[0]}
                </h2>
                <p style="color:#a0aec0;">Based on your skills, interests, and work style</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(result, unsafe_allow_html=False)

            st.markdown("---")
            st.markdown("""
            <div style="text-align:center; padding:1rem; color:#718096; font-size:0.85rem;">
                💡 These recommendations are AI-generated based on your inputs. Explore each career further before making decisions.
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("Something went wrong with the AI recommendation. Please try again.")
