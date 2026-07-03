from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path(__file__).with_name("greetings.txt")


def get_history_records():
    if not HISTORY_FILE.exists():
        return []
    return [line for line in HISTORY_FILE.read_text(encoding="utf-8").splitlines() if line]


def show_history():
    records = get_history_records()
    if not records:
        print("暂无历史问候记录。")
        return

    print("历史问候记录：")
    print("\n".join(records))


def show_recent_history():
    records = get_history_records()
    if not records:
        print("暂无历史问候记录，先输入名字生成一条问候吧。")
        return

    print("最近 3 条问候记录：")
    print("\n".join(records[-3:]))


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
        print("3. 查看最近 3 条问候记录")
        print("4. 退出")
        choice = input("请输入选项：").strip()

        if choice == "1":
            add_greeting()
        elif choice == "2":
            show_history()
        elif choice == "3":
            show_recent_history()
        elif choice == "4":
            print("再见！")
            break
        else:
            print("无效选项，请输入 1、2、3 或 4。")


if __name__ == "__main__":
    main()
