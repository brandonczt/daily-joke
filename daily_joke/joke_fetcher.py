import requests
import random
import os
import time

# 避免被 Cloudflare 拦截
HEADERS = {
    "User-Agent": "daily-joke/0.1 (https://github.com/yourname/daily-joke)"
}

BASE_URL = "https://v2.jokeapi.dev/joke/Any"

def get_random_joke_from_api():
    """
    从 JokeAPI 获取一个安全、适合大众的笑话。
    优先尝试中文，失败则回退到英文。
    """
    for lang in ["zh", "en"]:
        params = {
            "lang": lang,
            "safe-mode": "",  # 启用安全模式
            "blacklistFlags": "nsfw,religious,political,racist,sexist,explicit",
            "format": "json"
        }
        try:
            response = requests.get(BASE_URL, params=params, headers=HEADERS, timeout=5)
            response.raise_for_status()
            data = response.json()

            if data.get("error"):
                continue  # 该语言无笑话，尝试下一个

            if data["type"] == "single":
                return data["joke"]
            else:
                return f"{data['setup']} —— {data['delivery']}"

        except (requests.RequestException, KeyError, ValueError) as e:
            # 网络错误或解析失败，继续尝试
            continue

    # 所有语言都失败
    return "今日无笑，但愿你心中有光 😊"


def get_random_joke_from_file():
    """从本地文件读取一个随机笑话"""
    filepath = os.path.join(os.path.dirname(__file__), '..', 'data', 'jokes.txt')
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            jokes = [line.strip() for line in f if line.strip()]
        return random.choice(jokes) if jokes else "本地笑话库为空！"
    except FileNotFoundError:
        return "本地笑话文件未找到。"


def get_daily_joke(use_api=True):
    if use_api:
        return get_random_joke_from_api()
    else:
        return get_random_joke_from_file()