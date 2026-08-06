from flask import Flask, request

app = Flask(__name__)
ads = {
    1: {
        "title": "Продам телефон",
        "description": "Хорошее состояние",
        "owner": "Иван"
    },
    2: {
        "title": "Продам ноутбук",
        "description": "Игровой",
        "owner": "Петр"
    }
}
next_id = 3
@app.route("/ads", methods=["POST"])
def create_ad():
    global next_id

    data = request.json

    ad_id = next_id
    ads[ad_id] = data
    next_id += 1

    return {
        "id": ad_id,
        **data
    }

@app.route("/ads/<int:ad_id>", methods=["GET"])
def get_ad(ad_id):
    return ads[ad_id]

@app.route("/ads/<int:ad_id>", methods=["DELETE"])
def delete_ad(ad_id):
    del ads[ad_id]
    return {"message": "Объявление удалено"}

@app.route("/")
def home():
    return "Flask работает!"

if __name__ == "__main__":
    app.run(debug=True)