from pypresence import Presence
from datetime import datetime
import time
import sys
import io

# บังคับ stdout เป็น UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ---- CONFIG ----
CLIENT_ID = "1253933302033678477"  # ใส่ Application ID ของคุณ
LARGE_IMAGE = "large_image_name"   # ชื่อรูปใหญ่ (Art Asset)
SMALL_IMAGE = "small_image_name"   # ชื่อรูปเล็ก (Art Asset)

BUTTONS = [
    {"label": "Discord", "url": "https://discord.gg/ikgas"},
    {"label": "YouTube", "url": "https://www.youtube.com/watch?v=CjMIZ_Vzn8E"}
]

# ---- CONNECT ----
RPC = Presence(CLIENT_ID)
RPC.connect()

print("[LOG] Rich Presence connected!")

start_time = int(time.time())

def get_time():
    now = datetime.now()
    return now.strftime("%H:%M")

def get_date():
    now = datetime.now()
    return now.strftime("%d/%m/%Y")

while True:
    # สร้างข้อความแบบ Dynamic
    name = f"〈 {get_time()} - {get_date()} 〉"
    details = f"ทดสอบ | Python RPC"

    RPC.update(
        details=name,
        state=details,
        start=start_time,
        large_image=LARGE_IMAGE,
        large_text="Large Image Tooltip",
        small_image=SMALL_IMAGE,
        small_text="Small Image Tooltip",
        buttons=BUTTONS
    )

    print(f"[UPDATED] {name} | {details}")
    time.sleep(15)  # อัปเดตทุก 15 วิ
