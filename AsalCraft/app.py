from flask import Flask, render_template, send_from_directory, url_for, session, redirect
import os

app = Flask(__name__)
app.secret_key = "asalcraft_super_secret"

# تنظیم مسیر تصاویر
IMAGE_FOLDER = os.path.join(app.root_path, "static", "images")

@app.route("/")
def index():
    # لیست تصاویر موجود در فولدر images برای استفاده در قالب
    imgs = sorted([f for f in os.listdir(IMAGE_FOLDER) if f.lower().endswith((".png",".jpg",".jpeg","webp"))])
    # بعضی داده‌های نمونه برای فروشگاه/ادمین‌ها
    shop_items = [
        {"name":"PRMUM","price":250_000},
        {"name":"SUPERME","price":450_000},
        {"name":"STAN","price":90_000},
        {"name":"100 روبی","price":100_000},
    ]
    admins = [{"name":"ForMansor","role":"صاحب سرور"},{"name":"Legend_Amirr","role":"اونر سرور"}]
    gamemodes = [{"name":"Prison","desc":"جمع‌آوری منابع و ارتقا!"},{"name":"Survival","desc":"بقا و ماجراجویی"}]

    # برای تست وضعیت سرور (آنلاین/آفلاین) می‌توانی True/False یا منطق واقعی بگذاری
    server_online = True
    online_players = 12

    return render_template("index.html",
                           imgs=imgs,
                           shop_items=shop_items,
                           admins=admins,
                           gamemodes=gamemodes,
                           server_online=server_online,
                           online_players=online_players,
                           site_name="AsalCraft")

@app.route("/static/images/<path:filename>")
def images(filename):
    return send_from_directory(IMAGE_FOLDER, filename)

if __name__ == "__main__":
    os.makedirs(os.path.join("static","images"), exist_ok=True)
    app.run(debug=True)
