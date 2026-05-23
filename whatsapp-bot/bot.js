import {
    makeWASocket,
    useMultiFileAuthState,
    DisconnectReason,
    fetchLatestBaileysVersion
} from '@whiskeysockets/baileys';
import qrcode from 'qrcode-terminal';
import axios from 'axios';
import pino from 'pino';

const BACKEND_URL = 'https://your-project.up.railway.app/api/generate-site';
let isRunning = false;

async function startBot() {
    const { state, saveCreds } = await useMultiFileAuthState('session_auth');
    const { version } = await fetchLatestBaileysVersion();

    const sock = makeWASocket({
        version,
        auth: state,
        logger: pino({ level: 'silent' }),
        printQRInTerminal: false,
        browser: ['WA-AI Website Factory', 'Chrome', '1.0.0']
    });

    sock.ev.on("creds.update", saveCreds);

    sock.ev.on('connection.update', (update) => {
        const { connection, qr } = update;
        if (qr) qrcode.generate(qr, { small: true });
        if (connection === 'open') console.log('\n✨ ✅ BOT ONLINE ✨\n');
    });

    sock.ev.on("messages.upsert", async ({ messages }) => {
        try {
            const msg = messages[0];
            if (!msg.message || !msg.key.fromMe) return;
            if (isRunning) return;

            const text = msg.message.conversation || msg.message.extendedTextMessage?.text || "";
            if (!text || text.length < 5) return;

            // LOOP PREVENTION: Ignore any bot status messages
            const lowerText = text.toLowerCase();
            if (text.startsWith("⏳") || text.startsWith("✅") || lowerText.includes("wa-ai") || lowerText.includes("published")) {
                return;
            }

            console.log(`🚀 PROCESSING PROMPT: ${text}`);
            isRunning = true;

            const sender = msg.key.remoteJid;

            // 1. Send status
            await sock.sendMessage(sender, {
                text: "⏳ *WA-AI:* Designing your website and publishing to the cloud. \nPlease wait 45 seconds..."
            });

            // 2. Call backend
            const response = await axios.post(BACKEND_URL, { prompt: text });
            const data = response.data;

            // 3. Final Result
            if (data.live_url) {
                const isCloud = data.live_url.startsWith('https://');

                if (isCloud) {
                    // THE PROFESSIONAL BLUE LINK REPLY
                    const successReply = `✅ *Website Generated Successfully!* \n\n🌐 *YOUR LIVE URL:* \n${data.live_url}\n\n🚀 *Note:* Click the link above to view your website on any device!`;
                    await sock.sendMessage(sender, { text: successReply });
                } else {
                    // FALLBACK if Netlify still fails
                    const fallbackReply = `⚠️ *Local Version Ready:* \n${data.live_url}\n\n❌ *Cloud Deployment Error:* Could not reach Netlify. Please check Terminal 1 for the real error logs.`;
                    await sock.sendMessage(sender, { text: fallbackReply });
                }
            }

        } catch (error) {
            console.error("❌ ERROR:", error.message);
        } finally {
            isRunning = false;
        }
    });
}

startBot();
