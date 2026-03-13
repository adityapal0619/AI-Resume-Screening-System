# 🤖 AI Resume Screening System

An AI-powered Resume Screening System that automatically analyzes resumes and matches them with job descriptions using Machine Learning and Natural Language Processing (NLP).

This system helps recruiters quickly shortlist candidates by calculating a **match score** between a resume and job requirements.

---

# 📌 Features

✔ Upload resume (PDF)
✔ Extract text from resumes automatically
✔ Analyze resume skills using NLP
✔ Match resume with job description
✔ Generate candidate match score
✔ Automatically shortlist candidates

---

# 🧠 How It Works

1. User uploads a resume.
2. The system extracts text from the resume.
3. The text is cleaned and processed using NLP.
4. TF-IDF vectorization converts text into numerical vectors.
5. Cosine similarity compares the resume with the job description.
6. The system generates a **match score**.

---

# 🏗 System Architecture

Frontend → Backend API → Resume Parser → ML Model → Database

---

# ⚙️ Tech Stack

### Frontend

* HTML
* CSS
* JavaScript

### Backend

* Python
* Flask

### Machine Learning

* Scikit-learn
* NLP
* TF-IDF
* Cosine Similarity

### Database

* MongoDB / MySQL (Optional)

---

# 📂 Project Structure

AI-Resume-Screening-System

```
AI-Resume-Screening-System
│
├── frontend
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend
│   ├── app.py
│   ├── resume_parser.py
│   ├── model.py
│   └── utils.py
│
├── dataset
│   └── resumes.csv
│
├── models
│   └── model.pkl
│
└── requirements.txt
```

---

# 🚀 Installation

Clone the repository

```
git clone https://github.com/yourusername/AI-Resume-Screening-System.git](https://github.com/adityapal0619/AI-Resume-Screening-System
```

Move to project folder

```
cd AI-Resume-Screening-System
```

Install dependencies

```
pip install -r requirements.txt
```

Run the backend server

```
python app.py
```

Open the frontend in your browser

```
frontend/index.html
```

---

# 📊 Example Output

Resume uploaded successfully.

```
Match Score: 82.5%
```

Candidates with higher scores are shortlisted for the next hiring round.

---

# 🔮 Future Improvements

* Skill extraction using NLP
* Resume ranking system
* Multi-job comparison
* AI candidate recommendation
* Dashboard for recruiters
* Deep learning-based resume analysis

---

# 👨‍💻 Author

**Aditya Pal**

Software Developer | AI Enthusiast

---

# ⭐ Support

If you like this project, please ⭐ star the repository and share it with others.
