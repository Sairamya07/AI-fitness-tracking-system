<div align="center">
<div align="center">

<div align="center">

# 💪 AI Fitness Analysis System

### 🧠 Intelligent AI-Based Fitness Assessment & Personalized Workout Recommendation Platform

<img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=600&size=24&duration=3000&pause=1000&color=00C4FF&center=true&vCenter=true&width=900&lines=AI-Powered+Fitness+Analysis;Personalized+Workout+Recommendations;BMI+%7C+Calories+%7C+Health+Insights;Built+with+React+%2B+Flask+%2B+LLMs" alt="Typing Animation" />

![-----------------------------------------------------](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)

Generate personalized fitness analysis using Artificial Intelligence based on a user's health profile, body measurements, lifestyle, activity level, and fitness goals.

</div>

---

</div>
<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=180&section=header&text=AI%20Fitness%20Analysis%20System&fontSize=36&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Intelligent%20AI-Based%20Fitness%20Assessment%20%26%20Workout%20Recommendation%20Platform&descAlignY=55&descSize=16" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=800&color=6C63FF&center=true&vCenter=true&width=650&lines=Analyze+your+fitness+profile+with+AI;Get+personalized+workout+plans;Track+BMI%2C+Calories+%26+Water+Intake" alt="Typing SVG" />

</div>

---

# 📌 Overview

The **AI Fitness Analysis System** is a Full Stack AI-powered web application that provides personalized fitness analysis based on a user's health profile, body measurements, activity level, and fitness goals.

Unlike traditional fitness calculators, this system leverages a **Large Language Model (LLM)** to generate intelligent workout plans, health insights, calorie recommendations, and fitness improvement strategies tailored to each individual.

---
# 💻 **User Interface Showcase**

<!-- 🔁 Replace these 3 placeholder images with your own project screenshots.
     Swap the src path with your actual image, e.g. "screenshots/dashboard.png" -->

<div align="center">

<img src="<img width="1855" height="866" alt="Screenshot 2026-08-07 150712" src="https://github.com/user-attachments/assets/27c13b2e-3670-4559-965d-1cc154595d7e" />
<img src="<img width="1807" height="882" alt="Screenshot 2026-08-07 150753" src="https://github.com/user-attachments/assets/8008ea41-c666-4dea-994a-412b4f5c821e" />
" />
<img src="<img width="1842" height="876" alt="Screenshot 2026-08-07 150825" src="https://github.com/user-attachments/assets/927353ff-584b-4a7e-abcc-7fc51438945b" />
</div>

---

# 🚀 Features

- 🔐 Secure User Authentication
- 🤖 AI-Powered Fitness Analysis
- 📏 BMI Calculation
- 🔥 Daily Calorie Requirement Estimation
- 🏋 Personalized Workout Recommendations
- 💧 Daily Water Intake Suggestions
- 🧘 Lifestyle & Recovery Recommendations
- 📈 Fitness Progress Insights
- ⚡ Fast AI-Based Recommendations
- 📱 Fully Responsive User Interface
- 🔄 REST API-Based Architecture

---

# 🎯 Problem Statement

Many online fitness platforms provide generic workout routines that fail to consider individual differences.

Every person has unique characteristics such as:

- Age
- Gender
- Height
- Weight
- BMI
- Activity Level
- Lifestyle
- Fitness Goal

Following a generalized fitness plan can lead to ineffective results and increase the risk of injury or burnout.

---

# 💡 Solution

The application gathers user fitness information and sends it to an AI model for analysis.

The AI generates personalized recommendations, including:

- BMI Analysis
- Daily Calorie Requirement
- Personalized Workout Plan
- Weekly Exercise Schedule
- Water Intake Recommendation
- Recovery Tips
- Lifestyle Improvements
- Fitness & Nutrition Suggestions

---

# 🛠 Tech Stack

## Frontend
- React.js
- HTML5
- CSS3
- JavaScript

## Backend
- Python
- Flask
- REST API

## Artificial Intelligence
- Large Language Model (LLM)
- AI API Integration

## Database
- SQLite

## Development Tools
- Git
- GitHub
- VS Code
- Postman

---

# 🏗 System Architecture

```text
             User Profile

                  │
                  ▼

       React Frontend Interface

                  │
                  ▼

        Flask REST API Backend

                  │
                  ▼

       AI Fitness Analysis Engine

                  │
                  ▼

 Personalized Fitness Recommendations

                  │
                  ▼

      Interactive React Dashboard
```

---

# 🔄 Project Workflow

### Step 1
User creates an account or logs into the application.

⬇

### Step 2
User enters:
- Age
- Gender
- Height
- Weight
- Activity Level
- Fitness Goal

⬇

### Step 3
Frontend validates all user inputs.

⬇

### Step 4
The Flask backend receives the fitness data.

⬇

### Step 5
The backend constructs an AI prompt.

⬇

### Step 6
The prompt is sent to the Large Language Model.

⬇

### Step 7
The AI analyzes the user's profile.

⬇

### Step 8
The AI generates personalized fitness recommendations.

⬇

### Step 9
The frontend displays:
- BMI Report
- Daily Calories
- Workout Plan
- Water Intake
- Recovery Tips
- Health Suggestions

---

# 📡 API Example

## Analyze Fitness Profile

### Request

```http
POST /analyze-fitness
```

### Request Body

```json
{
  "age": 21,
  "gender": "Female",
  "height": 165,
  "weight": 60,
  "activity_level": "Moderate",
  "goal": "Build Muscle"
}
```

### Response

```json
{
  "bmi": "22.0",
  "calories": "2200 kcal",
  "workout_plan": "Strength Training - 5 Days/Week",
  "water": "3 Litres",
  "fitness_tips": "Increase protein intake and maintain consistency."
}
```

---

# 📂 Project Structure

```text
AI-Fitness-Analysis-System/

│

├── frontend/
│   ├── src/
│   ├── components/
│   ├── pages/
│   └── assets/

│

├── backend/
│   ├── app.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   └── requirements.txt

│

├── database/

├── screenshots/

├── README.md

└── LICENSE
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/AI-Fitness-Analysis-System.git
```

## Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python app.py
```

## Frontend Setup

```bash
cd frontend

npm install

npm start
```

---

# 🚀 Future Enhancements

- 📷 AI Pose Detection
- 🎥 Real-Time Exercise Monitoring
- 📊 Fitness Progress Dashboard
- 📅 Weekly Workout Planner
- 📄 Downloadable Fitness Reports (PDF)
- ⌚ Smartwatch Integration
- 🎤 Voice-Based Fitness Assistant
- 🥗 AI Nutrition Recommendations
- 🌍 Multi-Language Support
- 📈 Advanced Analytics & Performance Tracking

---

# ⚠ Limitations

- Requires an active internet connection.
- Depends on AI API availability.
- Recommendations are intended for fitness guidance and should not replace professional medical or fitness advice.

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Push your branch
5. Submit a Pull Request

---

# 👩‍💻 Developer

**Ramya Thangella**

Final Year B.Tech (Artificial Intelligence & Machine Learning)

Python Full Stack Developer | AI Enthusiast

📧 Email: ramyathangella434@gmail.com

🔗 LinkedIn: https://www.linkedin.com/in/ramyasritangella

🐙 GitHub: https://github.com/Sairamya07

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=160&section=footer&text=Thank%20You%20for%20Visiting!&fontSize=28&fontColor=ffffff&animation=twinkling" width="100%"/>

### ⭐ Star this Repository &nbsp;•&nbsp; 🍴 Fork it &nbsp;•&nbsp; 💡 Share your Feedback

</div>
