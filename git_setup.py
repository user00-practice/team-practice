"""最初に1回だけ動かす。「だれの変更か」を記録するための名前を、このプロジェクトに設定する"""
import subprocess
from pathlib import Path

HERE = Path(__file__).parent


def git(*args):
    return subprocess.run(["git", "-C", str(HERE), *args], capture_output=True, text=True, encoding="utf-8")


def ask_number():
    while True:
        text = input("自分の番号を入力して、Enter を押してください（例：03）： ").strip()
        if text.isdecimal() and 1 <= int(text) <= 15:
            return f"{int(text):02}"
        print("番号は、01 から 15 までの数字で入力してください。")


def main():
    try:
        inside = git("rev-parse", "--is-inside-work-tree")
    except FileNotFoundError:
        print("Git が見つかりません。講師に知らせてください。")
        return
    if inside.returncode != 0:
        print("このフォルダは、クローンしたものではないようです。講師に知らせてください。")
        return
    user = "user" + ask_number()
    for key, value in (("user.name", user), ("user.email", f"{user}@training.local")):
        if git("config", "--local", key, value).returncode != 0:
            print("設定できませんでした。講師に知らせてください。")
            return
    print()
    print("設定できました。今日使うのは、次の3つです。")
    print(f"  名前　　　　　： {user}")
    print(f"  ブランチの名前： feature/member-{user}")
    print(f"  直すファイル　： members/{user}.py")


if __name__ == "__main__":
    main()
