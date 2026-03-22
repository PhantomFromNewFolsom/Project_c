from flask import Flask
from data import db_session
from data.categories import Category
from data.users import User
from data.markets import Market

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'
#  пайтон файл, создающий БД (novito.db). Следует запустить, если нет папки db или если в этой папке нет самой БД


def add_user(username, password):
    """
    Функция добавляет пользователей в таблицу Users в БД novito.db
    :param username: <str> имя пользователя
    :param password: <str> пароль
    :return: None
    """
    user = User()
    user.username = username
    user.set_password(password)
    db_sess = db_session.create_session()
    db_sess.add(user)
    db_sess.commit()


def add_market(title, description, seller, img, category):
    """
    Функция добавляет товары в таблицу Users в БД novito.db
    :param title: <str>
    :param description: <str>
    :param seller: <int>
    :param img: <str>
    :param category: <str>
    :return: None
    """
    market = Market()
    market.title = title
    market.description = description
    market.seller = seller
    market.img = img
    db_sess = db_session.create_session()
    category = db_sess.query(Category).filter(Category.name == category).first()
    market.category_id = category.id
    db_sess.add(market)
    db_sess.commit()


def main():
    """
    Главная функция данного файла. Подключается к БД novito.db и заполняет её информацией, используя доп функции:
    add_user() и add_market()
    :return: None
    """
    db_session.global_init("db/novito.db")
    db_sess = db_session.create_session()
    for user in db_sess.query(User).all():
        print(user)

    # add_user("Oleg", "Oleg_World!2021")
    # add_user("Irina", "_25Irina52_")

    add_market("Красный свет", '''Кра́сный свет — нижняя из видимых часть светового спектра, где красный сектор соответствует излучению электромагнитной волны длиной в диапазоне около 625-740 nm. Субъктивно человеческим глазом красный свет воспринимается как самый «тёплый» и мягкий. Красные лучи ближе всего к инфракрасному излучению (тепловому).
В качестве условного сигнала или знака красный свет в современной культурной системе кодов имеет ярко выраженное запрещающее значение. Самый распространённый пример подобного рода — красный сигнал светофора.''', 1,
                "/static/images/red_light.png,  /static/images/red_light2.png, /static/images/red_light3.png",
               "Физические явления")

    add_market("Оранжевый свет", '''Оранжевый свет в физике — это электромагнитное излучение видимого диапазона с длиной волны примерно от 590 до 630 нм (нанометров). Он занимает промежуточное положение между желтым и красным цветами в спектре, с частотой волн около 476–508 ТГц. Оранжевый цвет возникает из-за излучения фотонов или рассеяния света в атмосфере. 
Физические характеристики и явления:
Диапазон: В спектре видимого света оранжевый свет находится между желтым (<590 нм) и красным (>630 нм).
Длина волны: 
590-630 нм.
Цвет при рассвете/закате: Во время восхода или заката Солнца солнечные лучи проходят через толстый слой атмосферы. Короткие волны (синий свет) рассеиваются, а длинные (оранжевый и красный) проходят, создавая соответствующее свечение.
Излучение: Атомы определенных веществ, например, натрия в уличных фонарях, могут излучать характерный оранжевый свет.
Смешение: В системе RGB оранжевый цвет получается комбинацией красного и зеленого света.''', 2,
            "/static/images/orange_light.png, /static/images/orange_light2.png", "Физические явления")

    #  app.run()


if __name__ == '__main__':
    main()
