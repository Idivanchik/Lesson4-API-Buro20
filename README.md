# Поиск на Genius.com

Данный проект может быть использован для поиска песен/артистов и их песен по названию или `id`, а также скачивания их обложек и текста с `Genius.com`.

## Как установить

Для запроса к серверу необходимо задать `Genius access token`. Для этого создаём файл `.env` и записываем в переменную `GENIUS_ACCESS_TOKEN` свой токен.

Также необходимо установить chromedriver. Для этого нужно скачать файл `chromedriver.exe` соответствующей вашему браузеру версии и поместить его в корневую папку проекта. 
Советую скачивать файл с официального [GitHub-репозитория](https://github.com/jsnjack/chromedriver/releases).

Python3 должен быть уже установлен. 
Затем используйте `pip` (или `pip3`, есть конфликт с Python2) для установки зависимостей:
```
pip install -r requirements.txt
```

## Пример запуска

```
>>>python search.py -s Lagtrain

==================================================

Searching by title: 

title: 稲葉曇 (Inabakumori) - ラグトレイン (Lagtrain) ft. 歌愛ユキ (Kaai Yuki) (Romanized)
artists: Genius Romanizations
text_url: https://genius.com/Genius-romanizations-inabakumori-lagtrain-ft-kaai-yuki-romanized-lyrics
image_url: https://images.genius.com/e59565e5f3af706dfcbd89f5796f5120.1000x1000x1.jpg
release_date: July 16, 2020
id: 6666513

...
>>>
```

## Цель проекта

Код написан в образовательных целях.
