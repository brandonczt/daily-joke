import argparse
from .joke_fetcher import get_daily_joke

def main():
    parser = argparse.ArgumentParser(description="每日一笑：获取一个笑话")
    parser.add_argument('--local', action='store_true', help='使用本地笑话库而非 API')
    args = parser.parse_args()

    joke = get_daily_joke(use_api=not args.local)
    print("\n😄 今日笑话：\n")
    print(joke)
    print("\n祝你今天开心！\n")

if __name__ == "__main__":
    main()