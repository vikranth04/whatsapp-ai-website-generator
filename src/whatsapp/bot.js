import {
    makeWASocket,
    useMultiFileAuthState,
    DisconnectReason,
    fetchLatestBaileysVersion
} from '@whiskeysockets/baileys';
import qrcode from 'qrcode-terminal';
import axios from 'axios';
import pino from 'pino';

const BACKEND_URL = 'http://127.0.0.1:8000/api/generate-site';
let isRunning = false;
const processedIds = new Set();

async function startBot() {
    console.log('🔄 Bot restarting for a clean session...');
    const { state, saveCreds } = await useMultiFileAuthState('session_auth');
    const { version } = await fetchLatestBaileysVersion();

    const sock = makeWASocket({
        version, auth: state,
        logger: pino({ level: 'silent' }), // HIDE ALL DECRYPTION ERRORS
        printQRInTerminal: false,
        browser: ['WA-AI Assistant', 'Chrome', '1.0.0']
    });

    sock.ev.on("creds.update", saveCreds);

    sock.ev.on('connection.update', (update) => {
        const { connection, qr } = update;
        if (qr) qrcode.generate(qr, { small: true });
        if (connection === 'open') console.log('\n✨ ✅ BOT IS LIVE & READY FOR YOUR PROMPT! ✨\n');
    });

    sock.ev.on("messages.upsert", async ({ messages }) => {
        try {
            const msg = messages[0];
            if (!msg.message || !msg.key.fromMe) return;

            // DUPLICATE & LOOP SHIELD
            if (processedIds.has(msg.key.id)) return;
            processedIds.add(msg.key.id);

            const text = msg.message.conversation || msg.message.extendedTextMessage?.text || "";
            if (!text || text.length < 5) return;

            // IGNORE bot status and success messages
            if (text.startsWith("⏳") || text.startsWith("✅") || text.includes("URL:")) return;

            if (isRunning) return;

            console.log(`📩 PROMPT DETECTED: ${text.substring(0, 30)}...`);
            isRunning = true;
            const sender = msg.key.remoteJid;

            await sock.sendMessage(sender, { text: "⏳ *WA-AI:* Designing and Deploying now... \nPlease wait 45 seconds." });

            const response = await axios.post(BACKEND_URL, { prompt: text });
            const data = response.data;

            if (data.live_url) {
                const isCloud = data.live_url.startsWith('https://');
                let reply = isCloud ?
                    `✅ *Website Generated Successfully!* \n\n🔗 *CLICK LINK:* \n${data.live_url} \n\n🚀 Your site is live on the internet!` :
                    `✅ *Local Preview Ready:* \n${data.live_url}\n\n⚠️ Cloud deployment failed. Check backend logs.`;

                await sock.sendMessage(sender, { text: reply });
                console.log('✅ TASK COMPLETE');
            }

        } catch (error) {
            console.error("❌ Error:", error.message);
        } finally {
            isRunning = false;
        }
    });
}

startBot();
