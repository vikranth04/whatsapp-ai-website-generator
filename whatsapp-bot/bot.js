import {
    makeWASocket,
    useMultiFileAuthState,
    fetchLatestBaileysVersion
} from '@whiskeysockets/baileys';
import qrcode from 'qrcode-terminal';
import axios from 'axios';
import pino from 'pino';

const BACKEND_URL = 'http://127.0.0.1:8000/api/generate-site';
let isRunning = false;

console.log('🚀 [START] Bot script is initializing...');

async function startBot() {
    try {
        console.log('📂 [1/4] Loading authentication files...');
        const { state, saveCreds } = await useMultiFileAuthState('session_auth');

        console.log('🌐 [2/4] Fetching latest WhatsApp server version...');
        const { version } = await fetchLatestBaileysVersion();
        console.log(`✅ Version: ${version.join('.')}`);

        console.log('⚡ [3/4] Opening connection to WhatsApp...');
        const sock = makeWASocket({
            version,
            auth: state,
            logger: pino({ level: 'error' }), // Show library errors
            printQRInTerminal: true,
            browser: ['WA-AI Assistant', 'Chrome', '1.0.0']
        });

        sock.ev.on("creds.update", saveCreds);

        sock.ev.on('connection.update', (update) => {
            const { connection, lastDisconnect, qr } = update;
            console.log('📡 [STATUS] Connection update:', connection || 'QR pending');

            if (qr) {
                console.log('📲 QR CODE DETECTED! SCAN NOW:');
                qrcode.generate(qr, { small: true });
            }

            if (connection === 'open') {
                console.log('\n✨ ✅ SUCCESS: BOT IS NOW LIVE! ✨\n');
            }

            if (connection === 'close') {
                console.log('🔌 Connection closed. Reason:', lastDisconnect?.error?.message || 'Unknown');
                startBot();
            }
        });

        sock.ev.on("messages.upsert", async ({ messages }) => {
            try {
                const msg = messages[0];
                if (!msg.message || !msg.key.fromMe) return;
                if (isRunning) return;

                const text = msg.message.conversation || msg.message.extendedTextMessage?.text || "";
                if (!text || text.length < 5) return;

                // Stop loop
                if (text.startsWith("⏳") || text.startsWith("✅") || text.includes("WA-AI:")) return;

                console.log(`📩 PROMPT RECEIVED: ${text}`);
                isRunning = true;
                const sender = msg.key.remoteJid;

                await sock.sendMessage(sender, { text: "⏳ *WA-AI:* Designing and Deploying now..." });
                const response = await axios.post(BACKEND_URL, { prompt: text });

                if (response.data.live_url) {
                    const replyText = `✅ *Website Generated!* \n\n🔗 *LIVE LINK:*\n${response.data.live_url}\n\n🚀 Click to view your site!`;
                    await sock.sendMessage(sender, { text: replyText });
                }
            } catch (err) {
                console.error("❌ Message Error:", err.message);
            } finally {
                isRunning = false;
            }
        });

    } catch (err) {
        console.error('❌ FATAL STARTUP ERROR:', err);
    }
}

// Keep process alive if it tries to exit
setInterval(() => {}, 1000);

startBot();
