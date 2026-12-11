# config.py
import os

# --- Bot 1: receives files from owner, runs checks ---
BOT_TOKEN      = os.getenv("BOT_TOKEN",      "9166293038:AAGI2NwTXVwTX-7Ndu7dQCOtHTzkLxabd4M")
OWNER_ID       = int(os.getenv("OWNER_ID",   "8627710307"))

# --- Bot 2: forwards hits ---
FORWARD_TOKEN  = os.getenv("FORWARD_TOKEN",  "8872438487:AAFg07ppOLktJGaKYXiY-niJgV-KPV7T5zE")
FORWARD_CHAT   = int(os.getenv("FORWARD_CHAT", "8627710307"))

# --- API creds (kept for future use / parity) ---
TG_API_ID      = int(os.getenv("TG_API_ID",  "37897922"))
TG_API_HASH    = os.getenv("TG_API_HASH",    "6761ebe743a7389115a99af249cbbae6")

# --- Runtime ---
STACK_LIMIT    = 40          # queued files
WORKERS        = 5           # "5 containers"
THREADS_PER_W  = 30          # threadpool per container
BATCH_LINES    = 15          # flush monitor batch at 15 lines
BATCH_SECONDS  = 8           # or flush every 8s
SEND_JITTER    = (0.15, 0.45)  # random sleep between TG sends
SEND_RETRY_MAX = 4

# --- Domains accepted (whole-file reject if any combo fails) ---
ALLOWED_DOMAINS = {
    "hotmail.be","hotmail.ca","hotmail.cl","hotmail.co.id","hotmail.co.il",
    "hotmail.co.in","hotmail.co.jp","hotmail.co.kr","hotmail.co.th","hotmail.co.uk",
    "hotmail.co.za","hotmail.com","hotmail.com.ar","hotmail.com.au","hotmail.com.br",
    "hotmail.com.hk","hotmail.com.tr","hotmail.com.tw","hotmail.com.vn","hotmail.cz",
    "hotmail.de","hotmail.dk","hotmail.es","hotmail.fi","hotmail.fr","hotmail.gr",
    "hotmail.hu","hotmail.it","hotmail.lt","hotmail.lv","hotmail.my","hotmail.nl",
    "hotmail.no","hotmail.ph","hotmail.rs","hotmail.se","hotmail.sg","hotmail.sk",
    "live.at","live.be","live.ca","live.cl","live.cn","live.co.jp","live.co.kr",
    "live.co.uk","live.co.za","live.com","live.com.ar","live.com.au","live.com.mx",
    "live.com.my","live.com.ph","live.com.pt","live.com.sg","live.de","live.dk",
    "live.fi","live.fr","live.hk","live.ie","live.in","live.it","live.jp","live.nl",
    "live.no","live.ru","live.se","livemail.tw","msn.com","outlook.at","outlook.be",
    "outlook.cl","outlook.co.id","outlook.co.il","outlook.co.th","outlook.com",
    "outlook.com.ar","outlook.com.au","outlook.com.br","outlook.com.gr","outlook.com.tr",
    "outlook.com.vn","outlook.cz","outlook.de","outlook.dk","outlook.es","outlook.fr",
    "outlook.hu","outlook.ie","outlook.in","outlook.it","outlook.jp","outlook.kr",
    "outlook.lv","outlook.my","outlook.ph","outlook.pt","outlook.sa","outlook.sg",
    "outlook.sk","windowslive.com",
}

# Hit types we forward (valid-xbox-only = ignored per request)
FORWARD_KINDS = {"gamepass", "minecraft", "gscore"}