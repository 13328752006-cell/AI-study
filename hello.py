"""第一次提交：Python 基础练习 —— 计算一组数据的平均值和方差。"""

scores = [85, 90, 78, 92, 88, 76, 95, 89]

mean = sum(scores) / len(scores)
variance = sum((x - mean) ** 2 for x in scores) / len(scores)

print(f"数据: {scores}")
print(f"平均值: {mean:.2f}")
print(f"方差: {variance:.2f}")
