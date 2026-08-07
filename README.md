# 💪 AI Fitness Tracking Analysis System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Framework-black?logo=flask)
![React](https://img.shields.io/badge/React-Frontend-61DAFB?logo=react)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql)
![Gemini AI](https://img.shields.io/badge/Gemini_AI-Powered-8E75B2?logo=google)
![Tailwind](https://img.shields.io/badge/Tailwind-CSS-38B2AC?logo=tailwindcss)
![License](https://img.shields.io/badge/License-MIT-green)

### Intelligent AI-Powered Fitness Tracking & Personalized Workout Platform

Track fitness, analyze health metrics, and receive AI-generated workout plans tailored to your unique profile.

</div>

---

# 📌 Overview

The **AI Fitness Tracking Analysis System** is a comprehensive Full Stack AI-powered web application that helps users monitor, analyze, and improve their overall fitness and health.

The platform combines fitness tracking, personalized workout recommendations, AI assistance, analytics dashboards, and modern web technologies to deliver a complete digital fitness experience.

Unlike traditional fitness apps, this system leverages **Google Gemini AI** to generate intelligent, personalized workout plans, nutrition guidance, and health insights based on each user's unique profile, goals, and progress.

---

# 🚀 Core Features

- 🔐 **Secure User Authentication** (JWT & Session-based)
- 📊 **Interactive Fitness Dashboard** with real-time metrics
- 🤖 **AI-Powered Workout Recommendations** (Gemini API)
-  **AI Fitness Chatbot** for personalized guidance
- 📈 **Progress Analytics** with interactive charts (Recharts)
- 🍽️ **Meal Image Recognition** (AI-powered nutrition detection)
- ️ **Pose Detection** (MediaPipe for exercise form analysis)
-  **Workout History** tracking and performance analysis
- 💧 **Daily Health Metrics** (Calories, Water, Sleep, Steps)
- 📱 **Fully Responsive UI** with Dark Mode support
-  **Modern Design** (Tailwind CSS + Framer Motion)

---

# 🎯 Problem Statement

Most fitness applications only record health data without providing personalized recommendations or intelligent insights.

Users struggle with:
- Generic workout plans that don't consider individual differences
- Lack of real-time AI guidance
- No personalized nutrition advice
- Difficulty tracking progress effectively
- Poor user experience and engagement

This project addresses these challenges by combining **Artificial Intelligence**, **data analytics**, and **modern web technologies** to create an intelligent fitness management platform.

---

# 💡 Solution

The application provides:

1. **Personalized AI Workout Plans** based on user profile (age, weight, height, goals, experience level)
2. **Real-time AI Chatbot** for instant fitness queries and guidance
3. **Interactive Analytics Dashboard** with visual progress tracking
4. **AI Meal Recognition** to analyze food nutrition from images
5. **Pose Detection** for exercise form correction and rep counting
6. **Comprehensive Health Tracking** (calories, water, sleep, steps, BMI)
7. **Workout History** with performance summaries and AI recommendations

---

# 🛠 Tech Stack

## Frontend
- **React.js** - Component-based UI framework
- **Tailwind CSS** - Utility-first styling
- **Framer Motion** - Smooth animations
- **Recharts** - Interactive data visualization
- **React Router** - Client-side routing
- **Axios** - HTTP requests
- **React Icons** - Icon library

## Backend
- **Python** - Programming language
- **Flask** - Web framework
- **Flask-RESTful** - REST API development
- **Flask-JWT-Extended** - JWT authentication
- **Flask-CORS** - Cross-origin resource sharing
- **SQLAlchemy** - ORM for database operations

## Database
- **PostgreSQL** - Primary database (or SQLite for development)

## Artificial Intelligence
- **Google Gemini API** - LLM for workout & nutrition recommendations
- **Prompt Engineering** - Custom AI prompt design
- **MediaPipe** - Pose detection for exercise analysis
- **OpenCV** - Computer vision for form correction

## Authentication
- **JWT Tokens** - Secure authentication
- **bcrypt** - Password hashing
- **Google OAuth** (Optional) - Social login

## Deployment
- **Frontend**: Vercel / Netlify
- **Backend**: Render / Railway
- **Database**: PostgreSQL (Neon / Supabase)

---

# 🏗 System Architecture
                User
                  │
                  ▼
        ┌─────────────────┐
        │ React Frontend  │
        │  (Tailwind CSS) │
        └────────────────┘
                 │
                 ▼
        ┌─────────────────┐
        │  Flask REST API │
        │   (JWT Auth)    │
        ────────┬────────┘
                 │
    ┌────────────┼────────────
    ▼            ▼            ▼

---

# 🔄 Project Workflow

### Step 1
User registers/logs in with secure JWT authentication

⬇

### Step 2
User completes profile setup (age, gender, height, weight, fitness goal, experience level)

⬇

### Step 3
Dashboard displays current fitness metrics and statistics

⬇

### Step 4
User requests AI workout plan or enters daily health metrics



### Step 5
Backend sends user profile + request to Google Gemini AI

⬇

### Step 6
Gemini generates personalized recommendations (workout, nutrition, tips)



### Step 7
Backend validates and stores AI response in database

⬇

### Step 8
Frontend displays results with interactive charts and animations

⬇

### Step 9
User tracks progress, chats with AI assistant, and reviews workout history

---

# 📊 Database Schema

## Users Table
- id (Primary Key)
- name, email, password (hashed)
- age, gender, height, weight
- fitness_goal, experience_level
- created_at, updated_at

## Workout Plans Table
- id, user_id (Foreign Key)
- workout_name, exercises (JSON)
- duration, difficulty, calories_burned
- created_at

## Chat History Table
- id, user_id (Foreign Key)
- user_message, ai_response
- created_at

## Fitness Metrics Table
- id, user_id (Foreign Key)
- date, steps, calories, water_intake
- sleep_hours, workout_duration
- weight, bmi

---

# 📡 API Endpoints

## Authentication
```http
POST   /api/auth/register          - User registration
POST   /api/auth/login             - User login
POST   /api/auth/logout            - User logout
GET    /api/auth/verify            - Verify JWT token
POST   /api/auth/forgot-password   - Password reset
GET    /api/profile                - Get user profile
PUT    /api/profile                - Update profile
POST   /api/analyze                - Analyze fitness metrics
GET    /api/report                 - Get fitness report
POST   /api/workout                - Log workout
GET    /api/workout/history        - Get workout history
POST   /api/workout/ai-recommend   - Get AI workout plan
POST   /api/chat                   - Send message to AI
GET    /api/chat/history           - Get chat history
DELETE /api/chat/history           - Clear chat history
DELETE /api/chat/:id               - Delete specific message
GET    /api/dashboard/stats        - Get dashboard statistics
GET    /api/analytics/progress     - Get progress analytics
POST   /api/meal/recognize         - Analyze food image

AI-Fitness-Tracking-Analysis/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── chatbot/
│   │   │   │   ├── ChatWidget.jsx
│   │   │   │   ├── ChatWindow.jsx
│   │   │   │   ├── ChatMessage.jsx
│   │   │   │   ── TypingIndicator.jsx
│   │   │   ├── dashboard/
│   │   │   │   ├── DashboardCards.jsx
│   │   │   │   ── ProgressCharts.jsx
│   │   │   ├── workout/
│   │   │   │   ├── WorkoutPlan.jsx
│   │   │   │   └── PoseDetection.jsx
│   │   │   └── common/
│   │   │       ├── Navbar.jsx
│   │   │       └── Sidebar.jsx
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Signup.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Profile.jsx
│   │   │   ├── Analytics.jsx
│   │   │   └── Settings.jsx
│   │   ├── services/
│   │   │   ├── api.js
│   │   │   ├── authService.js
│   │   │   └── chatService.js
│   │   ├── hooks/
│   │   │   ├── useAuth.js
│   │   │   ── useChat.js
│   │   ├── context/
│   │   │   └── AuthContext.jsx
│   │   ├── utils/
│   │   │   └── helpers.js
│   │   ├── App.jsx
│   │   └── index.js
│   ├── package.json
│   └── tailwind.config.js
│
── backend/
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── .env
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── workout.py
│   │   ├── chatbot.py
│   │   ├── analytics.py
│   │   └── meal.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── workout.py
│   │   ├── chat_history.py
│   │   └── fitness_metrics.py
│   │
│   ├── services/
│   │   ├── ai_service.py
│   │   ├── auth_service.py
│   │   └── pose_detection.py
│   │
│   ├── utils/
│   │   ├── prompts.py
│   │   └── validators.py
│   │
│   └── database/
│       └── database.db
│
├── screenshots/
│   ├── dashboard.png
│   ├── workout-plan.png
│   └── chatbot.png
│
├── README.md
└── LICENSE

