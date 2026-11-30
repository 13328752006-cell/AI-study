import json
def load_or_create(path):
    try:
        with open(path,"r",encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
       with open(path,"w",encoding="utf-8") as f:
        json.dump({},f,ensure_ascii=False,indent=2)
       return {}
    except json.JSONDecodeError:
        print("JSON格式错误")
        return None
# 测试 1：文件不存在（第一次运行）
data = load_or_create("test.json")
print(data)        # 应该输出 {}
# 此时文件夹里应该出现了 test.json，内容是 {}

# 测试 2：文件已存在（第二次运行）
data = load_or_create("test.json")
print(data)        # 应该还是输出 {}，但不会重新创建

# 测试 3：格式错误的文件
# 手动把 test.json 内容改成：{不是合法json}
data = load_or_create("test.json")
print(data)        # 应该打印错误提示，输出 None