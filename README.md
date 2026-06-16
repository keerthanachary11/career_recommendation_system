# 🧭 CareerIQ – AI-Powered Career Recommendation System

> Helping students discover their ideal tech career path using AI — built with Python, Streamlit, and LLaMA 3 (via Groq).

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red?style=flat-square&logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-LLaMA3-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📌 Problem Statement

Many students struggle to identify suitable tech career paths based on their interests and skills. CareerIQ solves this by using AI to analyze a student's profile and recommend the most suitable tech careers — with personalized explanations, match scores, and actionable next steps.

---

## 🚀 Features

- 🎯 Top 3 personalized career recommendations
- 🤖 Powered by LLaMA 3.3 (via Groq API — FREE)
- 📊 Match score out of 10 for each career
- 💡 Explains why each career fits the student
- 🛠️ Skills to develop for each career
- 👣 One actionable first step to get started today
- 🎨 Clean, modern dark-themed UI

---

## 🖥️ Demo

![CareerIQ Screenshot](screenshot.png)

> Fill in your skills and interests → Click "Find My Career Match" → Get AI-powered recommendations instantly.

---

## 🗂️ Project Structure

```
career_recommendation_system/
│
├── app.py                  # Main Streamlit app (UI)
├── recommender.py          # AI recommendation logic (Groq API)
├── careers_data.json       # 15 tech career profiles dataset
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/career-recommendation-system.git
cd career-recommendation-system
```

### 2. Create a Virtual Environment
```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Get Your FREE Groq API Key
1. Go to 👉 [console.groq.com](https://console.groq.com)
2. Sign up with Google
3. Click **API Keys** → **Create API Key**
4. Copy the key

### 5. Add Your API Key
Open `recommender.py` and replace line 18 with your key:
```python
client = Groq(api_key="your-groq-api-key-here")
```

### 6. Run the App
```bash
streamlit run app.py
```

The app will open at 👉 `http://localhost:8501`

---

## 🧠 How It Works

```
Student fills form  →  Profile sent to Groq AI  →  AI analyses 15 careers  →  Top 3 matches returned
```

1. Student enters their **skills, interests, work style, and experience level**
2. Their profile is sent to **LLaMA 3.3** (running on Groq) with the career dataset
3. The AI recommends the **Top 3 best-fit careers** with:
   - Match score (out of 10)
   - Why it fits the student specifically
   - Existing strengths relevant to the role
   - Skills to develop next
   - One actionable first step today

---

## 📦 Tech Stack

| Layer | Technology |
|-------|------------|
| UI | Streamlit |
| AI Model | LLaMA 3.3 70B (via Groq) |
| API Client | Groq Python SDK |
| Dataset | Custom JSON (15 tech careers) |
| Language | Python 3.10+ |

---

## 📊 Dataset

The `careers_data.json` file contains **15 tech career profiles**, each with:
- Required skills & matching interests
- Work style preferences
- Key tools & technologies
- Salary range (entry → senior)
- Growth potential
- Step-by-step learning roadmap

Careers included: Web Developer, Data Scientist, Cybersecurity Analyst, Mobile App Developer, Cloud Engineer, UI/UX Designer, AI Engineer, Database Administrator, DevOps Engineer, Game Developer, Blockchain Developer, IT Project Manager, Network Engineer, Machine Learning Engineer, Technical Writer.

---

## 📈 Future Improvements

- [ ] PDF export of recommendation results
- [ ] Career quiz / personality mode
- [ ] Expand dataset to 30+ careers
- [ ] Add learning resource links for each career
- [ ] Connect to real job market APIs (LinkedIn, O*NET)
- [ ] User login and recommendation history

---

## ⚠️ Important Note

> Before pushing to GitHub, make sure you **do not expose your API key** in the code. Replace it with an environment variable:
> ```python
> import os
> client = Groq(api_key=os.environ["GROQ_API_KEY"])
> ```
> And add a `.env` file or set the environment variable locally.

---

## 👨‍💻 Author

Built as part of an AI course project to demonstrate how AI can solve real student problems using personalized, data-driven recommendations.

---

## 📄 License

MIT License — free to use and modify for educational purposes.
