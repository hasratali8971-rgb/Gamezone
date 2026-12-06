import os
from flask import Flask
import threading

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is Alive!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web, daemon=True).start()
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import random, os

TOKEN = "9235711292:AAEwnBBdXYirK0vda4AnRsL0xhhDu_cRl0U"

# ============ 100 WORD PAIRS - SPY ============
WORD_PAIRS = [
    ("MANGO", "SEB"), ("CHAI", "COFFEE"), ("BIKE", "CAR"), ("CRICKET", "FOOTBALL"), ("DOG", "CAT"),
    ("PIZZA", "BURGER"), ("SCHOOL", "COLLEGE"), ("MOBILE", "LAPTOP"), ("RAIN", "SNOW"), ("GOLD", "SILVER"),
    ("LION", "TIGER"), ("ROSE", "LOTUS"), ("BAT", "BALL"), ("PEN", "PENCIL"), ("SUN", "MOON"),
    ("SINGING", "DANCING"), ("MOVIE", "WEBSERIES"), ("BEACH", "MOUNTAIN"), ("MOMO", "CHOWMEIN"), ("SAMOSA", "PAKODE"),
    ("BIRYANI", "PULAO"), ("DOCTOR", "TEACHER"), ("POLICE", "ARMY"), ("SINGER", "ACTOR"), ("INSTAGRAM", "WHATSAPP"),
    ("YOUTUBE", "NETFLIX"), ("PUBG", "FREE FIRE"), ("SHIRT", "T-SHIRT"), ("SHOES", "SANDAL"), ("WINTER", "SUMMER"),
    ("CHOCOLATE", "ICE CREAM"), ("CAKE", "PASTRY"), ("HOSPITAL", "SCHOOL"), ("TEMPLE", "MASJID"), ("RIVER", "SEA"),
    ("EAGLE", "PIGEON"), ("SNAKE", "LIZARD"), ("ELEPHANT", "HORSE"), ("GUITAR", "PIANO"), ("HOCKEY", "KABADDI"),
    ("LUDO", "CHESS"), ("MUMBAI", "DELHI"), ("GOA", "MANALI"), ("TRAIN", "PLANE"), ("BOOK", "COPY"),
    ("TV", "FRIDGE"), ("FAN", "AC"), ("RED", "BLUE"), ("BLACK", "WHITE"), ("COLD DRINK", "LASSI"),
    ("JALEBI", "GULAB JAMUN"), ("PARATHA", "ROTI"), ("DAL", "SABZI"), ("KING", "QUEEN"), ("HERO", "VILLAIN"),
    ("DAY", "NIGHT"), ("LIGHT", "DARK"), ("HAPPY", "SAD"), ("RICH", "POOR"), ("BIG", "SMALL"),
    ("FAST", "SLOW"), ("HOT", "COLD"), ("BOY", "GIRL"), ("FATHER", "MOTHER"), ("BROTHER", "SISTER"),
    ("FRIEND", "ENEMY"), ("LOVE", "HATE"), ("TRUTH", "LIE"), ("WATER", "JUICE"), ("MILK", "CURD"),
    ("BREAD", "BUTTER"), ("CHURCH", "GURUDWARA"), ("GARDEN", "PARK"), ("ROAD", "BRIDGE"), ("CYCLE", "SCOOTER"),
    ("HELICOPTER", "AEROPLANE"), ("BOAT", "SHIP"), ("FIRE", "WATER"), ("EARTH", "SKY"), ("TREE", "FLOWER"),
    ("APPLE", "ORANGE"), ("BANANA", "GRAPES"), ("ONION", "POTATO"), ("TOMATO", "CARROT"), ("FISH", "CHICKEN"),
    ("EGG", "PANEER"), ("GOLD CHAIN", "WATCH"), ("RING", "BRACELET"), ("CAP", "HAT"), ("JEANS", "TROUSER"),
    ("JACKET", "HOODIE"), ("UMBRELLA", "RAINCOAT"), ("CAMERA", "MOBILE"), ("KEYBOARD", "MOUSE"), ("CHARGER", "EARPHONE"),
    ("CANDLE", "BULB"), ("DOOR", "WINDOW"), ("CHAIR", "TABLE"), ("APPLE JUICE", "MANGO JUICE"),
]

spy_players = []
spy_votes = {}
saudagar_data = {}
ludo_players = {}
ludo_scores = {}
ludo_turn = 0
guess_data = {}
rps_data = {}

# ============ START - SAB KUCH YAHI AAYEGA ============
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = """🎮 WELCOME TO GAMEZONE BOT 🎮

Hey! Ek hi Bot me 6 Game Hai!

⚠️ PEHLE YE ZARUR KARO ⚠️
Spy Game ke liye sabko pehle BOT KO DM ME /start karna padega.
Nahi kiya to SECRET WORD DM me nahi milega!

━━━━━━━━━━━━━━━━━━━
🎮 6 GAME - KHELO:

1. 🕵️ WHO IS SPY
   /spy - Game banao
   /join - Join karo
   /startspy - Game shuru karo
   /vote - Spy ko vote karo
   Min 4 Player

2. 🎲 LUDO RACE
   /ludo - Game banao
   /joinludo - Join karo
   /startludo - Shuru karo
   /dice - Dice phenko
   Jo pehle 50 pe pahuncha jeeta!

3. 💰 SAUDAGAR
   /saudagar - Game dekho
   /buy - Property khareedo (500)
   /sell - Property becho (800)
   /daily - Daily 200 coins lo
   /balance - Balance dekho

4. 🎰 SLOT MACHINE
   /slot - Slot ghumao
   3 same aaye to JACKPOT!

5. ✊ ROCK PAPER SCISSOR
   /rps - Game shuru karo
   /rps_rock /rps_paper /rps_scissor

6. 🔢 NUMBER GUESS
   /guess - Game shuru karo
   Phir 1-10 me number bhejo

━━━━━━━━━━━━━━━━━━━
📖 Saare Commands ke liye: /help
❓ Kaise khelna hai: /howto
"""
    btn = [
        [InlineKeyboardButton("🕵️ Who is Spy - Khelo", callback_data="play_spy")],
        [InlineKeyboardButton("🎲 Ludo - Khelo", callback_data="play_ludo")],
        [InlineKeyboardButton("💰 Saudagar - Khelo", callback_data="play_saudagar")],
        [InlineKeyboardButton("🎰 Slot - Khelo", callback_data="play_slot")],
        [InlineKeyboardButton("✊ RPS - Khelo", callback_data="play_rps")],
        [InlineKeyboardButton("🔢 Number Guess - Khelo", callback_data="play_guess")],
        [InlineKeyboardButton("📖 Kaise Khelna Hai?", callback_data="howto")],
    ]
    await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(btn))

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 ALL COMMANDS:\n\n"
        "🕵️ SPY: /spy, /join, /startspy, /vote @name\n"
        "🎲 LUDO: /ludo, /joinludo, /startludo, /dice\n"
        "💰 SAUDAGAR: /saudagar, /buy, /sell, /daily, /balance\n"
        "🎰 SLOT: /slot\n"
        "✊ RPS: /rps, /rps_rock, /rps_paper, /rps_scissor\n"
        "🔢 GUESS: /guess\n"
        "🎮 MENU: /start, /game, /help, /howto"
    )

async def howto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ KAISE KHELNA HAI?\n\n"
        "1. SPY: Group me /spy likho, 4 log /join karo, /startspy likho. Sabke DM me word jayega. Hint do, Spy pakdo!\n\n"
        "2. LUDO: /ludo -> /joinludo -> /startludo -> /dice. 50 pe pahuncha jeeta!\n\n"
        "3. SAUDAGAR: /saudagar se 1000 coins milenge. /buy se property lo, /sell se becho. Sabse amir jeeta!\n\n"
        "4. SLOT: Bas /slot likho!\n\n"
        "5. RPS: /rps likho fir /rps_rock ya paper ya scissor!\n\n"
        "6. GUESS: /guess likho fir 1-10 me number bhejo!"
    )

async def game_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

# Button dabane pe kya hoga
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    if data == "play_spy": await q.message.reply_text("🕵️ SPY khelne ke liye group me likho:\n/spy\nPhir sab /join karo\nPhir /startspy")
    elif data == "play_ludo": await q.message.reply_text("🎲 LUDO khelne ke liye:\n/ludo\n/joinludo\n/startludo\n/dice")
    elif data == "play_saudagar": await q.message.reply_text("💰 SAUDAGAR khelne ke liye:\n/saudagar\n/buy\n/sell\n/daily")
    elif data == "play_slot": await q.message.reply_text("🎰 SLOT khelne ke liye bas:\n/slot likho!")
    elif data == "play_rps": await q.message.reply_text("✊ RPS khelne ke liye:\n/rps likho fir /rps_rock /rps_paper /rps_scissor")
    elif data == "play_guess": await q.message.reply_text("🔢 GUESS khelne ke liye:\n/guess likho fir 1-10 me number bhejo!")
    elif data == "howto": await howto(update, context)

# ============ 1. SPY - PURA ============
async def spy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global spy_players, spy_votes
    spy_players = []; spy_votes = {}
    await update.message.reply_text("🕵️ WHO IS SPY Ban Gaya!\n\n⚠️ SAB PEHLE DM ME /start KARO WARNA WORD NAHI MILEGA!\n\n/join - Join karo\nMin 4 Player chahiye\nSab aa jaye to /startspy likho")

async def join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    if u.id not in [p['id'] for p in spy_players]:
        spy_players.append({"id": u.id, "name": u.first_name})
        await update.message.reply_text(f"✅ {u.first_name} join ho gaya! Total: {len(spy_players)}/4+")
    else: await update.message.reply_text("Tu pehle se join hai!")

async def startspy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(spy_players) < 4:
        await update.message.reply_text(f"❌ Minimum 4 player chahiye! Abhi {len(spy_players)} hai. Aur logo ko /join karwao!")
        return
    spy = random.choice(spy_players)
    w1, w2 = random.choice(WORD_PAIRS)
    context.bot_data['spy_id'] = spy['id']
    for p in spy_players:
        try:
            if p['id'] == spy['id']:
                await context.bot.send_message(chat_id=p['id'], text=f"🕵️ TU SPY HAI!\n\n🍎 Tera Word: {w2}\nBach ke rehna! Hint aisa de ki pakde na jao.")
            else:
                await context.bot.send_message(chat_id=p['id'], text=f"🍋 Tera Word: {w1}\n\nSabko HINT do aur SPY ko pakdo!")
        except:
            await update.message.reply_text(f"❌ {p['name']} ne DM me /start nahi kiya! Pehle DM me /start karo fir /startspy dobara karo.")
            return
    await update.message.reply_text("🎮 GAME SHURU!\n\nSabke DM me word chala gaya!\nAb sab ek-ek karke apne word ka HINT do.\nPhir /vote @username se Spy ko vote karo!")

async def vote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Vote karne ke liye likho: /vote @username")
        return
    target = context.args[0]
    voter = update.effective_user.first_name
    spy_votes[voter] = target
    await update.message.reply_text(f"🗳️ {voter} ne {target} ko vote diya!\nTotal Votes: {len(spy_votes)}")

# ============ 2. LUDO - PURA ============
async def ludo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global ludo_players, ludo_scores, ludo_turn
    ludo_players = {}; ludo_scores = {}; ludo_turn = 0
    await update.message.reply_text("🎲 LUDO RACE Ban Gaya!\n\n/joinludo - Join karo\n/startludo - Shuru karo\n/dice - Dice phenko\nJo pehle 50 pe pahuncha wo WINNER!")

async def joinludo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    ludo_players[u.id] = u.first_name; ludo_scores[u.id] = 0
    await update.message.reply_text(f"✅ {u.first_name} Ludo me join! Total: {len(ludo_players)}")

async def startludo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(ludo_players) < 2:
        await update.message.reply_text("❌ Ludo ke liye minimum 2 player chahiye! /joinludo karo!")
        return
    await update.message.reply_text("🎲 Ludo Shuru! Apni baari pe /dice likho!")

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    if u.id not in ludo_scores:
        await update.message.reply_text("Pehle /joinludo karo!")
        return
    d = random.randint(1, 6)
    ludo_scores[u.id] += d
    s = ludo_scores[u.id]
    if s >= 50:
        await update.message.reply_text(f"🎉 {u.first_name} ne {d} phenka!\n📍 Score: {s}/50\n🏆 WINNER: {u.first_name}!")
        ludo_scores.clear()
    else:
        await update.message.reply_text(f"🎲 {u.first_name} ne phenka: {d}\n📍 Tera Score: {s}/50\nAgla player /dice likho!")

# ============ 3. SAUDAGAR - PURA ============
async def saudagar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if uid not in saudagar_data: saudagar_data[uid] = {"coins": 1000, "property": 0}
    p = saudagar_data[uid]
    await update.message.reply_text(f"💰 SAUDAGAR GAME\n\n👤 {update.effective_user.first_name}\n💵 Coins: {p['coins']}\n🏠 Property: {p['property']}\n\n/buy - Property khareedo (500 coins)\n/sell - Property becho (800 coins)\n/daily - Daily 200 coins FREE\n/balance - Apna balance dekho")

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    p = saudagar_data.get(uid, {"coins": 1000, "property": 0})
    if p["coins"] >= 500:
        p["coins"] -= 500; p["property"] += 1; saudagar_data[uid] = p
        await update.message.reply_text(f"✅ Property khareed li!\n💵 Bache: {p['coins']} | 🏠 Property: {p['property']}")
    else: await update.message.reply_text("❌ Coins kam hai! /daily likh ke 200 coins FREE le lo!")

async def sell(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    p = saudagar_data.get(uid, {"coins": 1000, "property": 0})
    if p["property"] > 0:
        p["property"] -= 1; p["coins"] += 800; saudagar_data[uid] = p
        await update.message.reply_text(f"✅ Property bech di! +800 coins\n💵 Ab: {p['coins']} | 🏠 Property: {p['property']}")
    else: await update.message.reply_text("❌ Tere paas property nahi hai! Pehle /buy kar!")

async def daily(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    p = saudagar_data.get(uid, {"coins": 1000, "property": 0})
    p["coins"] += 200; saudagar_data[uid] = p
    await update.message.reply_text(f"🎁 Daily Bonus: +200 coins!\n💵 Total Coins: {p['coins']}")

async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await saudagar(update, context)

# ============ 4. SLOT ============
async def slot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    e = ["🍒","🍋","🍇","💎","⭐","🔔"]
    a,b,c = random.choice(e), random.choice(e), random.choice(e)
    res = "🎉 JACKPOT! TU JEET GAYA!" if a==b==c else "😅 Phir try kar! /slot likh ke dobara ghumao"
    await update.message.reply_text(f"🎰 SLOT MACHINE\n\n| {a} | {b} | {c} |\n\n{res}")

# ============ 5. RPS ============
async def rps(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✊ ROCK PAPER SCISSOR\n\nEk chuno:\n/rps_rock - ✊ Patthar\n/rps_paper - 📄 Kagaz\n/rps_scissor - ✂️ Kainchi")

async def rps_play(update, context, user_choice):
    bot = random.choice(["rock","paper","scissor"])
    mp = {"rock":"✊ Patthar","paper":"📄 Kagaz","scissor":"✂️ Kainchi"}
    if user_choice == bot: res = "🤝 DRAW! Dobara khelo /rps"
    elif (user_choice=="rock" and bot=="scissor") or (user_choice=="paper" and bot=="rock") or (user_choice=="scissor" and bot=="paper"): res = "🎉 TU JEET GAYA!"
    else: res = "😅 BOT JEET GAYA! /rps se dobara khelo"
    await update.message.reply_text(f"Tu: {mp[user_choice]}\nBot: {mp[bot]}\n\n{res}")

async def rps_rock(update, context): await rps_play(update, context, "rock")
async def rps_paper(update, context): await rps_play(update, context, "paper")
async def rps_scissor(update, context): await rps_play(update, context, "scissor")

# ============ 6. GUESS ============
async def guess(update: Update, context: ContextTypes.DEFAULT_TYPE):
    guess_data[update.effective_chat.id] = random.randint(1, 10)
    await update.message.reply_text("🔢 NUMBER GUESS GAME\n\nMaine 1-10 me ek number socha hai!\nAb number bhejo, jaise 5\nJeetne pe bot batayega!")

async def guess_check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in guess_data: return
    try: num = int(update.message.text.strip())
    except: return
    target = guess_data[chat_id]
    if num == target:
        await update.message.reply_text(f"🎉 SAHI JAWAB! Number {target} hi tha! Tu jeet gaya!\nDobara khelne ke liye /guess likho!")
        del guess_data[chat_id]
    elif num < target: await update.message.reply_text("📈 Thoda UP jao! Bada number socho!")
    else: await update.message.reply_text("📉 Thoda DOWN aao! Chota number socho!")

# ============ ON KAISE HOGA? ============
app = ApplicationBuilder().token(TOKEN).build()
from telegram.ext import MessageHandler, filters
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("game", game_menu))
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(CommandHandler("howto", howto))
app.add_handler(CommandHandler("spy", spy))
app.add_handler(CommandHandler("join", join))
app.add_handler(CommandHandler("startspy", startspy))
app.add_handler(CommandHandler("vote", vote))
app.add_handler(CommandHandler("ludo", ludo))
app.add_handler(CommandHandler("joinludo", joinludo))
app.add_handler(CommandHandler("startludo", startludo))
app.add_handler(CommandHandler("dice", dice))
app.add_handler(CommandHandler("saudagar", saudagar))
app.add_handler(CommandHandler("buy", buy))
app.add_handler(CommandHandler("sell", sell))
app.add_handler(CommandHandler("daily", daily))
app.add_handler(CommandHandler("balance", balance))
app.add_handler(CommandHandler("slot", slot))
app.add_handler(CommandHandler("rps", rps))
app.add_handler(CommandHandler("rps_rock", rps_rock))
app.add_handler(CommandHandler("rps_paper", rps_paper))
app.add_handler(CommandHandler("rps_scissor", rps_scissor))
app.add_handler(CommandHandler("guess", guess))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, guess_check))
app.run_polling()
