import requests

CITY_NAME = "London"
OPENWEATHERMAP_API = "e7d1964a39564de4eebceb8a3ff369c2"
DICTIONARY_API = "a783099c-19e4-46b0-a710-1eb240b5fed7"


def get_lat_and_lon():
    url = "http://api.openweathermap.org/geo/1.0/direct"
    params = {
        "q": CITY_NAME,
        "appid": OPENWEATHERMAP_API,
    }

    data = requests.get(url=url, params=params).json()
    return data[0]["lat"], data[0]["lon"]


def get_city_data(lat, lon):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": str(lat),
        "lon": str(lon),
        "appid": OPENWEATHERMAP_API,
        "lang": "ru",
    }

    data = requests.get(url=url, params=params).json()
    return data


def get_word_info(word):
    url = (
        f"https://www.dictionaryapi.com/api/v3/"
        f"references/collegiate/json/{word}"
    )
    params = {
        "key": DICTIONARY_API,
    }

    data = requests.get(url=url, params=params).json()
    return data


if __name__ == "__main__":
    lat, lon = get_lat_and_lon()
    data = get_city_data(lat, lon)

    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    pressure = data["main"]["pressure"]
    humidity = data["main"]["humidity"]

    print(f"погода: {weather} {temp}")
    print(f"влажность: {humidity}")
    print(f"давление: {pressure}")

    word = "kill"
    data = get_word_info(word)

    print(f"формы: {data[0]['meta']['stems']}")
    print(f"Агрессивное: {'Да' if data[0]['meta']['offensive'] else 'Нет'}")
    print(f"по слогам: {data[0]['hwi']['hw']}")
    print(f"часть речи: {data[0]['fl']}")
    print(f"определение: {data[0]['def'][0]['sseq'][0][0][1]['dt'][0][1]}")