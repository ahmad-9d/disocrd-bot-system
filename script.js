// --- الإعدادات (تأكد من تعديلها) ---
const FLASK_SERVER_URL = "http://127.0.0.1:5000"; // عنوان خادم الفلاسك
const SECRET_KEY = "my_super_secret_key_12345"; // نفس المفتاح السري في ملف web_controller.py

// --- عناصر الصفحة ---
const statusIndicator = document.getElementById("bot-status-indicator");
const statusText = document.getElementById("bot-status-text");
const startBtn = document.getElementById("start-btn");
const restartBtn = document.getElementById("restart-btn");
const stopBtn = document.getElementById("stop-btn");

// --- دالة لإرسال الطلب للخادم ---
async function sendCommand(command) {
    const url = `${FLASK_SERVER_URL}/${command}?key=${SECRET_KEY}`;
    try {
        const response = await fetch(url);
        const data = await response.json();
        console.log(data);
        alert(data.message);
        checkBotStatus(); // تحديث الحالة بعد كل أمر
    } catch (error) {
        console.error("Error:", error);
        alert("فشل الاتصال بالخادم. تأكد من أن خادم الويب يعمل.");
    }
}

// --- دالة للتحقق من حالة البوت وتحديث الواجهة ---
async function checkBotStatus() {
    const url = `${FLASK_SERVER_URL}/status?key=${SECRET_KEY}`;
    try {
        const response = await fetch(url);
        if (!response.ok) {
            throw new Error('Server returned an error');
        }
        const data = await response.json();
        
        if (data.status === "running") {
            statusIndicator.classList.remove("offline");
            statusIndicator.classList.add("online");
            statusText.textContent = `البوت يعمل (PID: ${data.pid})`;
            startBtn.disabled = true;
            restartBtn.disabled = false;
            stopBtn.disabled = false;
        } else {
            statusIndicator.classList.remove("online");
            statusIndicator.classList.add("offline");
            statusText.textContent = "البوت متوقف";
            startBtn.disabled = false;
            restartBtn.disabled = true;
            stopBtn.disabled = true;
        }
    } catch (error) {
        console.error("Error checking status:", error);
        statusIndicator.classList.remove("online");
        statusIndicator.classList.add("offline");
        statusText.textContent = "فشل الاتصال بالخادم!";
        startBtn.disabled = false;
        restartBtn.disabled = false;
        stopBtn.disabled = false;
    }
}

// --- ربط الأزرار بالدوال ---
startBtn.addEventListener("click", () => sendCommand("start"));
restartBtn.addEventListener("click", () => sendCommand("restart"));
stopBtn.addEventListener("click", () => sendCommand("stop"));

// --- التحقق من الحالة عند تحميل الصفحة وكل 5 ثواني ---
document.addEventListener("DOMContentLoaded", checkBotStatus);
setInterval(checkBotStatus, 5000);