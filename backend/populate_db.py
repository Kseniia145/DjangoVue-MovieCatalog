#!/usr/bin/env python
"""
Скрипт для наповнення бази даних тестовими даними
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_catalog.settings')
django.setup()

from movies.models import Genre, Director, Movie

def populate_database():
    # Очищаємо існуючі дані (опціонально)
    Movie.objects.all().delete()
    Genre.objects.all().delete()
    Director.objects.all().delete()
    
    # Створюємо жанри
    genres_data = [
        'Драма',
        'Комедія',
        'Трилер',
        'Фантастика',
        'Бойовик',
        'Романтика',
        'Жахи',
        'Детектив',
        'Пригоди',
        'Анімація'
    ]
    
    genres = {}
    for genre_name in genres_data:
        genre, created = Genre.objects.get_or_create(name=genre_name)
        genres[genre_name] = genre
        print(f'Створено жанр: {genre_name}')
    
    # Створюємо режисерів (тільки анімаційні)
    directors_data = [
        'Роджер Аллерс',
        'Піт Доктер',
        'Ендрю Адамсон',
        'Бред Берд',
        'Джон Лассетер',
        'Байрон Говард',
        'Річ Мур',
        'Дон Холл',
        'Кріс Вільямс',
        'Дженніфер Лі',
        'Кріс Бак',
        'Дін ДеБлуа',
        'Майк Мітчелл',
        'Джош Кулі',
        'Ден Скенлон',
        'Аарон Блейз',
        'Роберт Лоуренс',
        'Майкл Ріда',
        'Деніел Стерлінг',
        'Тоні Банкрофт',
        'Ендрю Стентон',
        'Лі Анкріч',
        'Даррел Руні',
        'Рон Клементс',
        'Гері Трусдейл',
        'Кріс Міллер'
    ]
    
    directors = {}
    for director_name in directors_data:
        director, created = Director.objects.get_or_create(name=director_name)
        directors[director_name] = director
        print(f'Створено режисера: {director_name}')
    
    # Створюємо фільми (тільки анімаційні)
    movies_data = [
        {
            'title': 'Король Лев',
            'original_title': 'The Lion King',
            'description': 'Молодий лев намагається знайти своє місце в колі життя після трагічної смерті свого батька.',
            'release_year': 1994,
            'genre': 'Драма',
            'director': 'Роджер Аллерс',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/sKCr78MXSLixwmZ8DyJLrpMsd15.jpg'
        },
        {
            'title': 'Вгору',
            'original_title': 'Up',
            'description': '78-річний вдівець виконує мрію своєї покійної дружини, прив\'язавши тисячі повітряних куль до свого будинку.',
            'release_year': 2009,
            'genre': 'Пригоди',
            'director': 'Піт Доктер',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/mFvoEwSfLqbcWwFsDjQebn9bzFe.jpg'
        },
        {
            'title': 'Корпорація монстрів',
            'original_title': 'Monsters, Inc.',
            'description': 'У світі монстрів найкращі лякачі працюють для енергетичної корпорації, яка використовує крики дітей.',
            'release_year': 2001,
            'genre': 'Комедія',
            'director': 'Піт Доктер',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/wFSpyMsp7H0ttERbxY7Trlv8xry.jpg'
        },
        {
            'title': 'Шрек',
            'original_title': 'Shrek',
            'description': 'Зелений огр намагається врятувати принцесу, щоб повернути собі спокійне життя.',
            'release_year': 2001,
            'genre': 'Комедія',
            'director': 'Ендрю Адамсон',
            'poster_url': 'https://image.tmdb.org/t/p/w500/iB64vpL3dIObOtMZgX3RqdVdQDc.jpg'
        },
        {
            'title': 'Головою уперед',
            'original_title': 'Inside Out',
            'description': 'Після переїзду до Сан-Франциско 11-річна Райлі намагається адаптуватися до нового життя, поки її емоції намагаються контролювати її дії.',
            'release_year': 2015,
            'genre': 'Драма',
            'director': 'Піт Доктер',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/2H1TmgdfNtsKlU9jKdeNyYL5y8T.jpg'
        },
        {
            'title': 'Зоотрополіс',
            'original_title': 'Zootopia',
            'description': 'В оптимістичному місті, де тварини живуть разом, молода кролиця-поліцейська намагається розкрити змову.',
            'release_year': 2016,
            'genre': 'Детектив',
            'director': 'Байрон Говард',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/hlK0e0wAQ3VLuJcsfIYPvb4JVud.jpg'
        },
        {
            'title': 'Рататуй',
            'original_title': 'Ratatouille',
            'description': 'Щур намагається стати шеф-кухарем у найкращому ресторані Парижа.',
            'release_year': 2007,
            'genre': 'Комедія',
            'director': 'Бред Берд',
            'poster_url': 'https://image.tmdb.org/t/p/w500/t3vaWRPSf6WjDSamIkKDs1iQWna.jpg'
        },
        {
            'title': 'У пошуках Немо',
            'original_title': 'Finding Nemo',
            'description': 'Сором\'язливий риба-клоун намагається знайти свого зниклого сина Немо.',
            'release_year': 2003,
            'genre': 'Пригоди',
            'director': 'Ендрю Стентон',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/eHuGQ10FUzK1mdOY69wF5pGgEf5.jpg'
        },
        {
            'title': 'Історія іграшок',
            'original_title': 'Toy Story',
            'description': 'Іграшковий ковбой намагається врятувати свого друга від злого сусіда.',
            'release_year': 1995,
            'genre': 'Пригоди',
            'director': 'Джон Лассетер',
            'poster_url': 'https://image.tmdb.org/t/p/w500/uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg'
        },
        {
            'title': 'Історія іграшок 2',
            'original_title': 'Toy Story 2',
            'description': 'Коли Вуді викрадає колекціонер, Базз та інші іграшки вирушають на його порятунок.',
            'release_year': 1999,
            'genre': 'Пригоди',
            'director': 'Джон Лассетер',
            'poster_url': 'https://image.tmdb.org/t/p/w500/2MFIhZAW0CVlEQrFyqwa4U6zqJP.jpg'
        },
        {
            'title': 'Історія іграшок 3',
            'original_title': 'Toy Story 3',
            'description': 'Іграшки випадково потрапляють до дитячого садка, де вони зустрічають злого ведмедя.',
            'release_year': 2010,
            'genre': 'Драма',
            'director': 'Лі Анкріч',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/wG7nvy56wiY85ZqjEEuMU7rYRVP.jpg'
        },
        {
            'title': 'Університет монстрів',
            'original_title': 'Monsters University',
            'description': 'Майк та Саллі навчаються в Університеті Монстрів, де вони вперше зустрічаються.',
            'release_year': 2013,
            'genre': 'Комедія',
            'director': 'Ден Скенлон',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/y7thwJ7z5Bplv6vwl6RI0yteaDD.jpg'
        },
        {
            'title': 'Тачки',
            'original_title': 'Cars',
            'description': 'Чемпіон-гонщик випадково опиняється в маленькому містечку і знаходить новий сенс життя.',
            'release_year': 2006,
            'genre': 'Пригоди',
            'director': 'Джон Лассетер',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/2Touk3m5gzsqr1VsvxypdyHY5ci.jpg'
        },
        {
            'title': 'ВАЛЛ-І',
            'original_title': 'WALL-E',
            'description': 'Робот-сміттєзбирач на покинутій Землі знаходить рослину і вирушає в космос.',
            'release_year': 2008,
            'genre': 'Фантастика',
            'director': 'Ендрю Стентон',
            'poster_url': 'https://image.tmdb.org/t/p/w500/hbhFnRzzg6ZDmm8YAmxBnQpQIPh.jpg'
        },
        {
            'title': 'Неймовірні',
            'original_title': 'The Incredibles',
            'description': 'Сім\'я супергероїв намагається жити нормальним життям, але змушена повернутися до боротьби зі злом.',
            'release_year': 2004,
            'genre': 'Бойовик',
            'director': 'Бред Берд',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/2LqaLgk4Z226KkgPJuiOQ58wvrm.jpg'
        },
        {
            'title': 'Неймовірні 2',
            'original_title': 'Incredibles 2',
            'description': 'Містер Неймовірний залишається вдома з дітьми, поки Еластична жінка рятує світ.',
            'release_year': 2018,
            'genre': 'Бойовик',
            'director': 'Бред Берд',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/9lFKBtaVIhP7E2Pk0IY1CwTKTMZ.jpg'
        },
        {
            'title': 'Король Лев 2: Гордість Сімби',
            'original_title': 'The Lion King 2: Simba\'s Pride',
            'description': 'Дочка Сімби Кіара закохується в сина вигнаного Шрама, що загрожує королівству.',
            'release_year': 1998,
            'genre': 'Драма',
            'director': 'Даррел Руні',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/sWR1x6UCMCGN9xEf8RGhPS934X0.jpg'
        },
        {
            'title': 'Аладдін',
            'original_title': 'Aladdin',
            'description': 'Бідний хлопчик знаходить лампу з джином, який може виконати три бажання.',
            'release_year': 1992,
            'genre': 'Пригоди',
            'director': 'Рон Клементс',
            'poster_url': 'https://image.tmdb.org/t/p/w500/3iYQTLGoy7QnjcUYRJy4YrAgGvp.jpg'
        },
        {
            'title': 'Красуня і Чудовисько',
            'original_title': 'Beauty and the Beast',
            'description': 'Молода дівчина потрапляє в замок звіра і намагається розкрити його таємницю.',
            'release_year': 1991,
            'genre': 'Романтика',
            'director': 'Гері Трусдейл',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/hUJ0UvQ5tgE2Z9WpfuduVSdiCiU.jpg'
        },
        {
            'title': 'Русалонька',
            'original_title': 'The Little Mermaid',
            'description': 'Молода русалка мріє стати людиною і закохується в принца.',
            'release_year': 1989,
            'genre': 'Романтика',
            'director': 'Рон Клементс',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/plcZXvI310FkbwIptvd6rqk63LP.jpg'
        },
        {
            'title': 'Моана',
            'original_title': 'Moana',
            'description': 'Дочка вождя вирушає в подорож, щоб врятувати свій острів від знищення.',
            'release_year': 2016,
            'genre': 'Пригоди',
            'director': 'Рон Клементс',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/9tzN8sPbyod2dsa0lwuvrwBDWra.jpg'
        },
        {
            'title': 'Крижане серце',
            'original_title': 'Frozen',
            'description': 'Принцеса Ельза випадково перетворює королівство на зиму своєю магією.',
            'release_year': 2013,
            'genre': 'Пригоди',
            'director': 'Кріс Бак',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/itAKcobTYGpYT8Phwjd8c9hleTo.jpg'
        },
        {
            'title': 'Крижане серце 2',
            'original_title': 'Frozen II',
            'description': 'Ельза та Анна вирушають в подорож до зачарованого лісу, щоб дізнатися правду про минуле.',
            'release_year': 2019,
            'genre': 'Пригоди',
            'director': 'Кріс Бак',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/pjeMs3yqRmFL3giJy4PMXWZTTPa.jpg'
        },
        {
            'title': 'Коко',
            'original_title': 'Coco',
            'description': '12-річний хлопчик потрапляє в світ мертвих і намагається знайти свого музиканта-предка.',
            'release_year': 2017,
            'genre': 'Драма',
            'director': 'Лі Анкріч',
            'poster_url': 'https://image.tmdb.org/t/p/w500/gGEsBPAijhVUFoiNpgZXqRVWJt2.jpg'
        },
        {
            'title': 'Шрек 2',
            'original_title': 'Shrek 2',
            'description': 'Шрек та Фіона подорожують до королівства, щоб зустрітися з батьками принцеси.',
            'release_year': 2004,
            'genre': 'Комедія',
            'director': 'Ендрю Адамсон',
            'poster_url': 'https://image.tmdb.org/t/p/w500/2yYP0PQjG8zVqturh1BAqu2Tixl.jpg'
        },
        {
            'title': 'Шрек Третій',
            'original_title': 'Shrek the Third',
            'description': 'Шрек намагається знайти спадкоємця трону, щоб йому не довелося стати королем.',
            'release_year': 2007,
            'genre': 'Комедія',
            'director': 'Кріс Міллер',
            'poster_url': 'https://www.themoviedb.org/t/p/w1280/n4SexGGQzI26E269tfpa80MZaGV.jpg'
        }
    ]
    
    for movie_data in movies_data:
        movie = Movie.objects.create(
            title=movie_data['title'],
            original_title=movie_data.get('original_title', ''),
            description=movie_data['description'],
            release_year=movie_data['release_year'],
            genre=genres[movie_data['genre']],
            director=directors[movie_data['director']],
            poster_url=movie_data.get('poster_url', '')
        )
        print(f'Створено фільм: {movie.title} ({movie.release_year})')
    
    print('\nБаза даних успішно наповнена!')
    print(f'Створено: {Genre.objects.count()} жанрів, {Director.objects.count()} режисерів, {Movie.objects.count()} фільмів')

if __name__ == '__main__':
    populate_database()



