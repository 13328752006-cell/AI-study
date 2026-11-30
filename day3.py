data = {
    "code": 200,
    "msg": "success",
    "data": {
        "total": 2,
        "list": [
            {"name": "少羽", "age": 20, "major": "数学", "score": [60, 60, 60]},
            {"name": "小明", "age": 19, "major": "语文", "score": [80, 85, 90]}
        ]
    }
}
if data["code"] == 200:
    print("请求成功")
for nm in data["data"]["list"]:
    print(nm["name"],nm["major"])
print(data["data"]["list"][1]["score"])
data["data"]["list"][0]["score"].append(85)
print(data["data"]["list"][0]['score'])
print(sum(data["data"]["list"][0]["score"])/len(data["data"]["list"][0]['score']))
#day3
def add_student(name,major):
    with open("students.txt","a",encoding="utf-8") as f:
        f.write(f"姓名:{name},专业:{major}\n") 
def read_students():
    with open("students.txt","r",encoding="utf-8") as f:
        for line in f:
            print(line.strip())
add_student("少羽", "数学")
add_student("小明", "语文")
read_students()

#第二题
def is_even(n):
    if n%2 == 0:
        print(True)
    else:
        print(False)
is_even(4)

def get_max(nums):
    max_num =nums[0]
    for num in nums:
        if num > max_num:
         max_num = num
    return max_num
print(get_max([1,2,3,4,7,89]))

import json
data = {
    "code": 200,
    "msg": "success",
    "data": {
        "list": [
            {"name": "少羽", "major": "数学"},
            {"name": "小明", "major": "语文"}
        ]
    }
}
with open("data.json","w",encoding="utf_8")as f:
    json.dump(data,f,ensure_ascii=False)
with open("data.json","r",encoding="utf_8")as f:
    print(json.load(f)["data"]["list"][0]["name"])