import requests
import os

URL = "https://dreamdoveshop.myshopify.com/products/calamity-trio-pins.js"

def send_wechat(sendkey, title, message):
    api = f"https://sctapi.ftqq.com/{sendkey}.send"
    data = {
        "title": title,
        "desp": message
    }
    requests.post(api, data=data)

def check_stock(sendkey, debug_mode=False):
    response = requests.get(URL)
    data = response.json()

    variants = data["variants"]

    status_text = ""
    all_available = True

    for v in variants:
        name = v["title"]
        available = v["available"]
        status_text += f"{name}：{'有货' if available else '无货'}\n"
        if not available:
            all_available = False

    if debug_mode:
        send_wechat(sendkey, "🧪 调试推送", status_text)
        print("调试模式：已强制发送推送")
        return

    if all_available:
        send_wechat(sendkey, "🔥 补货提醒！", "三个变体全部有货！\n\n" + status_text)
        print("已发送补货通知")
    else:
        print("未全部有货")

if __name__ == "__main__":
    sendkey = os.environ.get("SENDKEY")
    debug_mode = os.environ.get("DEBUG") == "true"
    check_stock(sendkey, debug_mode)
