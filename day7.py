# 学生成绩管理系统
# 完整收尾参考版（基于 AI学习/day7.py 继续完善）

import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("student.json")

student = [
    {"姓名": "小明", "成绩": 90},
    {"姓名": "小军", "成绩": 80},
    {"姓名": "小红", "成绩": 70},
]


def add_student():
    name = input("姓名：").strip()

    if not name:
        print("姓名不能为空")
        return

    for item in student:
        if item["姓名"] == name:
            print("该学生已经存在")
            return

    score_text = input("成绩：").strip()

    try:
        score = int(score_text)
    except ValueError:
        print("成绩必须是整数")
        return

    if score < 0 or score > 100:
        print("成绩必须在 0—100 之间")
        return

    student.append({"姓名": name, "成绩": score})
    print("添加成功")


def show_all():
    if not student:
        print("目前没有学生信息")
        return

    print(f"{'姓名':<10}{'成绩':<10}")
    print("-" * 20)
    for item in student:
        print(f"{item['姓名']:<10}{item['成绩']:<10}")


def find_student():
    if not student:
        print("目前没有学生信息")
        return

    name = input("姓名：").strip()

    for item in student:
        if item["姓名"] == name:
            print(f"存在该学生，成绩为：{item['成绩']}")
            return

    print("不存在该学生")


def sort_student():
    if not student:
        print("目前没有学生信息")
        return

    student.sort(key=lambda item: item["成绩"], reverse=True)
    print("排序为：")
    show_all()


def save_data():
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(student, file, ensure_ascii=False, indent=4)
    except OSError as error:
        print(f"保存失败：{error}")
        return

    print(f"保存成功：{DATA_FILE}")


def load_data():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("还没有保存过学生数据")
        return
    except json.JSONDecodeError:
        print("文件内容损坏，无法读取")
        return
    except OSError as error:
        print(f"读取失败：{error}")
        return

    if not isinstance(data, list):
        print("文件内容不是学生列表")
        return

    for item in data:
        if not isinstance(item, dict):
            print("学生数据格式不正确")
            return

        if "姓名" not in item or "成绩" not in item:
            print("学生缺少姓名或成绩字段")
            return

        name = item["姓名"]
        score = item["成绩"]

        if not isinstance(name, str) or not name.strip():
            print("学生姓名格式不正确")
            return

        if not isinstance(score, (int, float)) or isinstance(score, bool):
            print("学生成绩必须是数字")
            return

        if score < 0 or score > 100:
            print("学生成绩必须在 0—100 之间")
            return

    student[:] = data
    print(f"读取成功，共 {len(student)} 名学生")


def menu():
    while True:
        print("1.添加学生")
        print("2.查看所有学生")
        print("3.查找学生")
        print("4.按成绩排序")
        print("5.保存文件")
        print("6.从文件读取")
        print("0.退出")

        choice = input("请选择(0-6)：").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_all()
        elif choice == "3":
            find_student()
        elif choice == "4":
            sort_student()
        elif choice == "5":
            save_data()
        elif choice == "6":
            load_data()
        elif choice == "0":
            print("结束")
            break
        else:
            print("输入无效，请重新选择")


if __name__ == "__main__":
    menu()
