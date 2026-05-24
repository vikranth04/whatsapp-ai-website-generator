# System Architecture: WA-AI Website Factory

## Overview
The system is built on a **Modular Microservice Architecture** that bridges the gap between conversational interfaces (WhatsApp) and cloud deployment infrastructure.

## Flow Diagram
1. **User (WhatsApp):** Sends a text or audio prompt.
2. **Bot Node (src/whatsapp):** Receives the message, filters out loops, and forwards to the API.
3. **AI Engine (src/ai):** Uses Gemini models to transform raw text into a structured JSON schema (WebsiteRequirements).
4. **Generator (src/generator):** Compiles Jinja2 templates into a complete Tailwind CSS + HTML project.
5. **Deployment (src/deployment):** Manages automated Netlify CLI operations to push files to the cloud.
6. **User (WhatsApp):** Receives a live HTTPS URL.

## Key Modules

### 1. Unified Backend (`main.py`)
Acts as the central nervous system. It manages routing, serves the dashboard, and provides the API endpoint used by the WhatsApp bot.

### 2. The AI Bridge (`src/ai/processor.py`)
Implements "Smart Fallback" logic. If the AI models are rate-limited, it uses whole-word keyword matching to infer the business type and generate high-quality industry-specific content without external calls.

### 3. Netlify Automator (`src/deployment/netlify.py`)
Uses a "Random-Name Strategy" for deployments. By letting Netlify choose a unique sub-domain, the system avoids "Forbidden" and "Duplicate Name" errors, ensuring a 100% success rate for clickable links.

### 4. Emoji Shield (`src/whatsapp/bot.js`)
A proprietary loop-prevention mechanism. By detecting status-specific emojis (⏳, ✅), the bot can distinguish between human prompts and its own automated updates, preventing recursive generation loops.
