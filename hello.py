from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path(__file__).with_name("greetings.txt")


def show_history():
    if not HISTORY_FILE.exists() or not HISTORY_FILE.read_text(encoding="utf-8").strip():
        print("暂无历史问候记录。")
        return

    print("历史问候记录：")
    print(HISTORY_FILE.read_text(encoding="utf-8").rstrip())


def add_greeting():
    while True:
        name = input("请输入名字（直接回车重新输入，输入 q 退出）：").strip()
        if name.lower() == "q":
            return
        if name:
            break
        print("名字不能为空，请重新输入，或输入 q 退出。")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    greeting = f"你好，{name}！"
    record = f"{now} - {name}"

    print(greeting)
    with HISTORY_FILE.open("a", encoding="utf-8") as file:
        file.write(record + "\n")


def main():
    while True:
        print("\n请选择：")
        print("1. 输入名字并问候")
        print("2. 查看历史问候记录")
        print("3. 退出")
        choice = input("请输入选项：").strip()

        if choice == "1":
            add_greeting()
        elif choice == "2":
            show_history()
        elif choice == "3":
            print("再见！")
            break
        else:
            print("无效选项，请输入 1、2 或 3。")


if __name__ == "__main__":
    main()
