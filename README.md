# WhatsApp AI Website Generator 🚀

An automated AI-powered system that accepts website requests via WhatsApp and delivers fully deployed, production-ready websites in under 60 seconds.

## 🌟 Overview
This project bridges the gap between a simple chat interface and professional web development. By simply messaging a description of a business to a WhatsApp bot, the system:
1. **Extracts Requirements**: Uses Gemini AI to understand the business type, theme, and sections.
2. **Generates Code**: Programmatically builds a responsive HTML5 + Tailwind CSS project.
3. **Automates Deployment**: Build-free deployment instantly to Netlify.
4. **Delivers Results**: Sends the live hosted URL back to the user on WhatsApp.

---

## 🏗️ Architecture
- **WhatsApp Bot (Node.js/Baileys)**: Handles real-time messaging and authentication.
- **FastAPI Backend (Python)**: Orchestrates the AI logic and deployment pipeline.
- **AI Engine (Gemini Pro)**: Processes natural language into structured JSON.
- **Instant Deployer**: Integrated Netlify CLI for zero-build static hosting.

---

## 🚀 Setup Instructions

### 1. Prerequisites
- **Node.js** (v18+)
- **Python** (v3.9+)
- **Netlify Account** (Free tier)

### 2. Installation
1. **Clone the repo**
2. **Backend Setup**:
   ```bash
   cd backend
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env # Add your keys here
   ```
3. **Bot Setup**:
   ```bash
   cd whatsapp-bot
   npm install
   ```

### 3. Running the System
1. **Start Backend**: `uvicorn main:app --reload`
2. **Start Bot**: `node bot.js` (Scan the QR code in terminal)

---

## 📝 Testing Scenarios
- **Restaurant**: "Create a pizza shop website called 'Mama Mia' with a warm red theme."
- **Portfolio**: "Build a clean portfolio for a software engineer named Vikranth."
- **SaaS**: "Generate a landing page for an AI startup with dark mode and neon green accents."

---

## 🛠️ Tech Stack Justification
- **FastAPI**: Chosen for its high performance and native support for Pydantic (data validation).
- **Baileys**: Used for WhatsApp integration because it is open-source and doesn't require the restrictive WhatsApp Business API approval.
- **Tailwind CSS (CDN)**: Optimized for "No-Build" deployment, allowing websites to go live in seconds rather than minutes.

---

## ⚠️ Known Limitations
- The system currently generates single-page landing pages.
- Deployment requires a valid Netlify Personal Access Token.

## 🔮 Future Improvements
- **Voice Support**: Implement Whisper API to transcribe voice notes into prompts.
- **Editing Mode**: Allow users to reply "Make the header blue" to modify existing sites.
- **Template Library**: Add more diverse UI layouts for different industries.

---
Built as part of the **ElevateBox Internship Screening Task**. 🚀
