🇮🇳 Yojana Sathi — Citizen Welfare Scheme Discovery Portal

Bridging the gap between Indian citizens and public welfare schemes through instant, rule-based eligibility screening.

Yojana Sathi ("Companion for Welfare Schemes") is a full-stack web application built with Python (Flask) and Pandas that simplifies the discovery of Central and State Government welfare schemes. Instead of navigating dozens of fragmented department websites, citizens can enter basic demographic and socioeconomic details once to receive a personalized list of schemes they qualify for—complete with benefit highlights, required document checklists, and official .gov.in application links.

🎯 Problem & Motivation

Every year, substantial public welfare allocations—across scholarships, farmer income support, health assurance, housing subsidies, and micro-credit loans—remain underutilized due to complex eligibility jargon and scattered portals. Yojana Sathi solves this by offering:

Zero-Friction Screening: No login or sensitive personal IDs (like Aadhaar numbers) required to check eligibility.

Plain-Language Summaries: Converts dense government guidelines into clear financial benefits and document checklists.

Unified Discovery: Combines personalized matching with a searchable directory across sectors.

✨ Key Features

🔍 Smart Eligibility Screener (/find)

Evaluates citizen inputs—Age, Gender, Annual Family Income, Social Category (General, OBC, SC, ST, EWS), Primary Occupation, and State/UT—against structured scheme rules.

✅ Personalized Results Dashboard (/results)

Displays qualifying schemes matched to the user's profile summary, highlighting financial benefits, eligibility criteria, and direct links to official portals.

📚 Complete Scheme Directory (/explore)

Browse and filter all curated Central and State welfare initiatives across sectors such as Agriculture, Education, Healthcare, Women & Child, Housing, Employment & MSMEs, and Senior Citizen Pensions.

📱 Responsive Civic-First UI

Clean, accessible interface built with semantic HTML5, custom CSS, and interactive JavaScript for seamless use across desktop and mobile devices.

🛠️ Tech Stack

Layer

Technologies

Backend

Python 3, Flask

Data Processing

Pandas, OpenPyXL

Frontend

HTML5 (Jinja2 Templates), CSS3, Vanilla JavaScript

Version Control

Git & GitHub

📂 Project Structure

yojana_sathi_web/
├── app.py                  # Flask routes, data loading & eligibility filtering engine
├── requirements.txt        # Python dependencies (Flask, pandas, openpyxl)
├── .gitignore              # Excludes virtual environment (venv/) & cache files
├── README.md               # Project documentation
├── static/
│   ├── css/
│   │   └── style.css       # Custom styling, civic color palette & responsive layout
│   └── js/
│       └── script.js       # Client-side UI interactivity
└── templates/
    ├── base.html           # Master layout with navigation header & footer
    ├── index.html          # Landing page with platform overview & quick links
    ├── find.html           # Citizen eligibility questionnaire form
    ├── results.html        # Personalized matched schemes view
    ├── explore.html        # Full scheme directory & category browser
    └── about.html          # Mission, methodology & official disclaimer


🚀 Installation & Local Setup

1. Clone the Repository

git clone https://github.com/<your-username>/yojana-sathi-web.git
cd yojana-sathi-web


2. Create & Activate a Virtual Environment

Windows (PowerShell):

python -m venv venv
venv\Scripts\activate


(Note: If PowerShell blocks script activation, run Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser once and retry.)

macOS / Linux:

python3 -m venv venv
source venv/bin/activate


3. Install Dependencies

pip install -r requirements.txt


4. Start the Application

python app.py


Once the server starts, open your browser and visit http://127.0.0.1:5000.

🗺️ Application Routes

Route

View

Description

/

Home

Overview of Yojana Sathi, key highlights, and quick navigation

/find

Find Schemes

Interactive form to input citizen demographics and socioeconomic profile

/results

Matched Results

Filtered list of eligible schemes based on submitted form criteria

/explore

Explore Directory

Full catalog of available Central and State welfare schemes

/about

About

Information on platform methodology, accessibility, and legal disclaimer

⚠️ Disclaimer

Yojana Sathi is an informational civic-tech prototype created for educational and public awareness purposes. While scheme rules reflect authentic Central and State welfare guidelines, final eligibility verification and formal applications must always be completed through the respective official Government of India (.gov.in / .nic.in) portals.
