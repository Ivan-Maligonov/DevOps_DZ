import urllib.request


def get_ip():
    url = "https://api.ipify.org"

    try:
        response = urllib.request.urlopen(url)
        ip = response.read().decode("utf-8")

        print("Сервис определения IP:")
        print(url)
        print("Ваш внешний IP-адрес:", ip)

    except Exception as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    get_ip()