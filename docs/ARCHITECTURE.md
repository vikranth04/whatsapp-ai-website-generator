# Architecture Document - WhatsApp AI Website Generator

## 🌐 System Overview
The system is designed to provide an end-to-end automated pipeline for website creation and deployment via a simple WhatsApp interface.

## 🧱 Component Breakdown

### 1. WhatsApp Bot (Messaging Layer)
- **Technology**: Node.js, Baileys (@whiskeysockets/baileys).
- **Responsibility**:
  - Authenticates via QR code to link a WhatsApp account.
  - Listens for incoming text messages (prompts).
  - Provides immediate feedback to users ("AI is processing...").
  - Bridges the communication between the user and the FastAPI backend.

### 2. FastAPI Backend (Orchestration Layer)
- **Technology**: Python, FastAPI.
- **Responsibility**:
  - Exposes an API endpoint `/api/generate-site`.
  - Coordinates the AI processing, site generation, and deployment tasks.
  - Handles environment variable management (API keys).

### 3. AI Processor (Intelligence Layer)
- **Technology**: Google Gemini Pro.
- **Responsibility**:
  - Parses unstructured natural language (e.g., "I want a dark theme pizza site") into structured JSON requirements.
  - Generates professional copy for headers, about sections, and services.

### 4. Website Generation Engine (Building Layer)
- **Technology**: Python, React, Vite, Tailwind CSS.
- **Responsibility**:
  - Creates a full React/Vite project directory programmatically.
  - Injects AI-generated content into specialized components.
  - Configures Tailwind CSS themes dynamically based on AI requirements.

### 5. Automated Deployment (Hosting Layer)
- **Technology**: Netlify CLI (Automated via API).
- **Responsibility**:
  - Executes `npm install` and `npm run build` on the generated source code.
  - Deploys the static `dist` folder to Netlify's cloud infrastructure.
  - Returns a unique, live `https://` subdomain.

## 🔄 Data Flow
1. **Input**: User sends WhatsApp message -> Bot.
2. **Analysis**: Bot sends prompt to FastAPI -> Gemini AI returns structured JSON.
3. **Synthesis**: FastAPI triggers Site Generator -> Creates React/Vite files.
4. **Build**: FastAPI runs `npm build` in the new site directory.
5. **Publish**: FastAPI runs `netlify deploy` -> Receives live URL.
6. **Output**: FastAPI returns URL to Bot -> Bot replies to User on WhatsApp.

## 🛡️ Error Handling
- **Backend Offline**: Bot notifies user if the generation server cannot be reached.
- **AI Failure**: Fallback templates are used if requirements extraction fails.
- **Deployment Timeout**: The system retries building/deploying up to 3 times before reporting an error.

---
🚀 *Designed for the ElevateBox Internship Screening Task.*
