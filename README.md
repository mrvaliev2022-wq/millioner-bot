# 🏆 Kim bo'lmoqchi millioner? — Telegram Mini App

## Loyiha tarkibi
```
millioner-bot/
├── index.html        ← Mini App (o'yin sahifasi)
├── bot.py            ← Telegram bot
├── requirements.txt  ← Python kutubxonalar
├── railway.toml      ← Railway konfiguratsiya
└── .env.example      ← Muhit o'zgaruvchilari namunasi
```

---

## 🚀 Deploy qilish — bosqichma-bosqich

### 1-QADAM: GitHub'ga yuklash
1. GitHub.com ga kiring
2. "New repository" tugmasini bosing
3. Nom: `millioner-bot`
4. Public tanlang → "Create repository"
5. Barcha fayllarni yuklang (drag & drop yoki git orqali)

### 2-QADAM: Railway'da MiniApp deploy
1. railway.com ga kiring
2. "New Project" → "Deploy from GitHub repo"
3. `millioner-bot` reponi tanlang
4. Service nomi: `miniapp`
5. Start command: `python -m http.server $PORT --directory .`
6. Deploy tugagach — "Settings" → "Networking" → "Generate Domain"
7. URL ni nusxalang: `https://millioner-bot-xxx.up.railway.app`

### 3-QADAM: Railway'da Bot deploy
1. Xuddi shu loyihada "New Service" → "GitHub Repo" (yana shu repo)
2. Service nomi: `bot`
3. Start command: `python bot.py`
4. "Variables" bo'limiga kiring va qo'shing:
   ```
   BOT_TOKEN = 1234567890:AAHxxxxxxxxxxxxxxxxxxxxxx
   WEBAPP_URL = https://millioner-bot-xxx.up.railway.app
   ```
5. Deploy tugmasi!

### 4-QADAM: BotFather'da Mini App ulash
1. Telegramda @BotFather oching
2. `/newapp` yozing
3. Botingizni tanlang
4. Mini App nomi: `Millioner O'yini`
5. URL: Railway'dan olgan URL'ingizni kiriting
6. Tayyor! ✅

---

## ✅ Tekshirish
- Telegram'da botingizni oching
- `/start` yozing
- "O'yinni boshlash" tugmasini bosing
- O'yin ochilishi kerak!

---

## 🆘 Muammolar
- Bot ishlamasa → Railway'da BOT_TOKEN to'g'ri kiritilganini tekshiring
- O'yin ochilmasa → WEBAPP_URL https:// bilan boshlanishini tekshiring
- Mini App xato bersа → BotFather'da URL to'g'ri ekanligini tekshiring
