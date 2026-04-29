from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Данные хранятся в списках и словарях
countries = [
    {"id": 1, "name": "Япония", "capital": "Токио", "flag": "🇯🇵", "description": "Страна восходящего солнца, известная технологиями и традициями"},
    {"id": 2, "name": "Китай", "capital": "Пекин", "flag": "🇨🇳", "description": "Древняя цивилизация с богатейшей историей"},
    {"id": 3, "name": "Корея", "capital": "Сеул", "flag": "🇰🇷", "description": "Страна утренней свежести, родина K-pop"},
    {"id": 4, "name": "Таиланд", "capital": "Бангкок", "flag": "🇹🇭", "description": "Страна улыбок с прекрасными пляжами"},
    {"id": 5, "name": "Вьетнам", "capital": "Ханой", "flag": "🇻🇳", "description": "Экзотическая страна с уникальной культурой"},
]

dishes = [
    {"id": 1, "name": "Суши", "country": "Япония", "price": 450, "image": "🍣", "description": "Традиционное японское блюдо с рисом и морепродуктами"},
    {"id": 2, "name": "Рамен", "country": "Япония", "price": 380, "image": "🍜", "description": "Наваристый суп с лапшой и яйцом"},
    {"id": 3, "name": "Димсамы", "country": "Китай", "price": 320, "image": "🥟", "description": "Китайские пельмени на пару"},
    {"id": 4, "name": "Пад Тай", "country": "Таиланд", "price": 420, "image": "🍝", "description": "Жареная рисовая лапша с креветками"},
    {"id": 5, "name": "Фо Бо", "country": "Вьетнам", "price": 390, "image": "🍲", "description": "Вьетнамский суп с говядиной и зеленью"},
    {"id": 6, "name": "Кимчи", "country": "Корея", "price": 250, "image": "🥬", "description": "Острая ферментированная капуста"},
]

gallery_images = [
    {"id": 1, "title": "Гора Фудзи", "emoji": "🗻", "country": "Япония"},
    {"id": 2, "title": "Великая Китайская стена", "emoji": "🧱", "country": "Китай"},
    {"id": 3, "title": "Храм", "emoji": "⛩️", "country": "Япония"},
    {"id": 4, "title": "Дракон", "emoji": "🐉", "country": "Китай"},
    {"id": 5, "title": "Самурай", "emoji": "⚔️", "country": "Япония"},
    {"id": 6, "title": "Лотос", "emoji": "🪷", "country": "Вьетнам"},
    {"id": 7, "title": "Фонарь", "emoji": "🏮", "country": "Китай"},
    {"id": 8, "title": "Тигр", "emoji": "🐯", "country": "Корея"},
]

comments_list = [
    {"id": 1, "name": "Анна", "text": "Отличный сайт! Очень понравилась кухня Азии", "rating": 5},
    {"id": 2, "name": "Иван", "text": "Хочу попробовать настоящий рамен в Японии!", "rating": 5},
]


@app.route('/')
def index():
    return render_template('index.html', countries=countries, dishes=dishes[:3])


@app.route('/gallery')
def gallery():
    return render_template('gallery.html', images=gallery_images)


@app.route('/kitchen')
def kitchen():
    search = request.args.get('search', '')
    filtered = dishes
    if search:
        filtered = [d for d in dishes if search.lower() in d['name'].lower() or search.lower() in d['country'].lower()]
    return render_template('kitchen.html', dishes=filtered, search=search)


@app.route('/contacts', methods=['GET', 'POST'])
def contacts():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        if name and message:
            comments_list.append({
                "id": len(comments_list) + 1,
                "name": name,
                "text": message,
                "rating": 5
            })
            return redirect(url_for('comments_page'))
    return render_template('contacts.html')


@app.route('/comments')
def comments_page():
    return render_template('comments.html', comments=comments_list)


if __name__ == '__main__':
    app.run(debug=True)
