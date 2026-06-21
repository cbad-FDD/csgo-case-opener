from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# 武器库:每件武器有名字、稀有度、图片URL、权重(决定抽中概率)
WEAPONS = [
    {"name": "AK-47 | 红线",     "rarity": "受限",   "color": "#8847ff",
     "img": "https://www.csgodatabase.com/images/skins/webp/AK-47_Redline.webp", "weight": 40},
    {"name": "AWP | 二西莫夫",   "rarity": "隐秘",   "color": "#eb4b4b",
     "img": "https://www.csgodatabase.com/images/skins/webp/AWP_Asiimov.webp", "weight": 15},
    {"name": "沙漠之鹰 | 烈焰",  "rarity": "保密",   "color": "#d32ce6",
     "img": "https://www.csgodatabase.com/images/skins/webp/Desert_Eagle_Blaze.webp", "weight": 25},
    {"name": "M4A4 | 咆哮",      "rarity": "隐秘",   "color": "#eb4b4b",
     "img": "https://www.csgodatabase.com/images/skins/webp/M4A4_Howl.webp", "weight": 5},
    {"name": "格洛克 | 水元素",  "rarity": "军规",   "color": "#4b69ff",
     "img": "https://www.csgodatabase.com/images/skins/webp/Glock-18_Water_Elemental.webp", "weight": 60},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/open")
def open_case():
    # 按权重随机抽一件武器
    weapons = WEAPONS
    weights = [w["weight"] for w in weapons]
    result = random.choices(weapons, weights=weights, k=1)[0]
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)