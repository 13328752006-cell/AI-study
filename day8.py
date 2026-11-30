"""day8：成绩统计练习 —— 输入成绩，计算平均分和等级。"""

scores = []

while True:
    raw = input("输入成绩（输入 q 结束）: ").strip()
    if raw.lower() == "q":
        break
    try:
        scores.append(float(raw))
    except ValueError:
        print("请输入数字")

if not scores:
    print("没有输入成绩")
else:
    avg = sum(scores) / len(scores)
    print(f"共 {len(scores)} 个成绩，平均分 {avg:.1f}")
    if avg >= 90:
        print("等级：优秀")
    elif avg >= 80:
        print("等级：良好")
    elif avg >= 60:
        print("等级：及格")
    else:
        print("等级：不及格")
