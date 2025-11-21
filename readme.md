# 🚀 Easy Issues Finder

A simple and powerful CLI tool that helps you instantly discover beginner-friendly GitHub issues like **good first issue**, **help wanted**, and more — using GitHub’s Search API.

This tool is perfect for:
- Open-source beginners  
- Students who want real contribution experience  
- Developers building a strong GitHub profile  
- Anyone who wants fast, high-quality contribution suggestions  

---

## ⭐ Features
- 🔍 Fetch beginner-friendly GitHub issues instantly  
- 🏷️ Filter by labels, languages, stars, or creation date  
- 📄 Clean and readable table output  
- 🌐 Interactive Mode — open issues directly in your browser by entering the index  
- 📦 Export results as CSV  
- 🔐 Secure token handling using `.env`  
- ⚠️ `.env` and `.venv` fully ignored — token always safe  

---

## 📥 Installation

### 1️⃣ Clone the repo
```bash
git clone https://github.com/anishr-aj/Easy-Issues-Finder.git
cd Easy-Issues-Finder
2️⃣ Create and activate virtual environment
Windows

bash
Copy code
python -m venv .venv
.venv\Scripts\activate
Mac/Linux

bash
Copy code
python3 -m venv .venv
source .venv/bin/activate
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Add GitHub Token
Create a new .env file:

ini
Copy code
GITHUB_TOKEN=your_github_token_here
(Your token stays private — .env is ignored by Git.)

🛠️ Usage
Basic Search
bash
Copy code
python easy_issues_finder.py
Filter by language
bash
Copy code
python easy_issues_finder.py --language python
Filter by stars
bash
Copy code
python easy_issues_finder.py --min-stars 100
Filter by labels
bash
Copy code
python easy_issues_finder.py --labels "good first issue,help wanted"
Export CSV
bash
Copy code
python easy_issues_finder.py --csv issues.csv
Interactive Mode (open issue in browser)
After results appear:

pgsql
Copy code
Enter issue number to open in browser: 4
🔒 Token Safety
Your .env file contains your GitHub token — never commit it.
This project already includes a .gitignore that hides:

bash
Copy code
.env
.venv/
__pycache__/
So your token remains 100% secure when pushing to GitHub.

📁 Folder Structure
bash
Copy code
Easy-Issues-Finder/
│── easy_issues_finder.py
│── .gitignore
│── .env (ignored)
│── .env.example
│── README.md
│── .venv/

🤝 Contributing
Pull requests are welcome.
If you want to add:
A GUI
Smart ranking system
AI-based contribution suggestions
Browser extension version
Feel free to open an issue!

📜 License
MIT License © 2025 anishr-aj

⭐ Support
If this project helped you, drop a ⭐ on the repo — it motivates me to build more cool stuff!