import time
import urllib.request
import urllib.parse

# --- 니 텔레그램 정보 여기 정확히 넣어 ---
BOT_TOKEN = "9288952403:AAGJP1-VrN9FoV1hv5eDBRQg_xW7YSiLUFU"
CHAT_ID = "8098393991"

def send_telegram(text):
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        data = urllib.parse.urlencode({"chat_id": CHAT_ID, "text": text}).encode('utf-8')
        req = urllib.request.Request(url, data=data)
        urllib.request.urlopen(req, timeout=10)
    except Exception:
        pass

# 이 줄이 실행되면 무조건 텔레그램으로 알림 와야 함
send_telegram("[*] 봇 코드 실행 성공. 연결됨!")

# 코드가 죽지 않고 계속 살아있게 대기
while True:
    time.sleep(10)
