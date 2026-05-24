# WA-AI Website Factory 🚀

## What This Does
WA-AI Website Factory is an end-to-end automation tool that turns a simple WhatsApp voice or text message into a live, professional website in under 60 seconds. It uses Google's Gemini AI to understand business requirements, generates a modern responsive React-style site, and instantly deploys it to the global internet via Netlify.

## Tech Stack
- **AI Engine:** Google Gemini Pro/Flash (Advanced content extraction)
- **WhatsApp Bridge:** Node.js + @whiskeysockets/baileys
- **Backend API:** Python + FastAPI (Unified system)
- **Deployment:** Netlify CLI (Automated cloud hosting)
- **Templating:** Jinja2 (Dynamic HTML/Tailwind generation)
- **Visuals:** Unsplash API (Context-aware imagery)

## Installation
1. **Clone the Repo:**
   ```bash
   git clone [your-repo-url]
   cd INTERN
   ```
2. **Setup Python Environment:**
   ```bash
   cd backend
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   cd ..
   ```
3. **Setup Node Dependencies:**
   ```bash
   npm install
   ```

## Environment Variables
Create a `.env` file in the root directory with the following:
- `GEMINI_API_KEY`: Your Google AI Studio key.
- `NETLIFY_AUTH_TOKEN`: Your Netlify Personal Access Token (for cloud deployment).
- `PROJECT_NAME`: "WA-AI Website Factory"

## How to Run
### 1. Start the Unified Engine (Terminal 1)
```powershell
.\backend\venv\Scripts\python.exe main.py
```
### 2. Start the WhatsApp Bot (Terminal 2)
```powershell
node src/whatsapp/bot.js
```

## Testing
1. Open WhatsApp on your phone.
2. Go to your **"Message Yourself"** chat.
3. Send a prompt like: *"Create a gym website called Iron Pulse with a black and gold theme."*
4. Wait for the instant acknowledgment and the final blue clickable Netlify link!

## Limitations
- **Gemini Free Tier:** May hit rate limits if too many prompts are sent in 1 minute (handled by our smart fallback).
- **Static Templates:** Current version uses a highly dynamic master template; future versions will support multiple layout architectures.

## Future Improvements
- **Interactive Editing:** Allow users to reply "Change color to red" to update the live site.
- **Domain Mapping:** Connect custom .com domains automatically.
- **Multi-Page Support:** Generate full multi-page sites (About, Services, Blog) from a single prompt.
