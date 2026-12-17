student =[
 {"姓名":"小明","成绩":90},
 {"姓名":"小军","成绩":80},
 {"姓名":"小红","成绩":70}
]
def add_student():
    name = input("姓名：").strip()

    if not name:
        print("姓名不能为空")
        return

    for s in student:
        if s["姓名"] == name:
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
  if len(student) == 0:
    print("表内无信息")
    return
  print("姓名","成绩")
  for x in student:
    print(x["姓名"],x["成绩"])

def find_student():
    name = input("姓名：").strip()
    for s in student:
     if s["姓名"] == name: 
      print("存在该学生")
      return
    else:
      print("不存在该学生")
      return
def sort_student():
  student.sort(key=lambda s:s["成绩"],reverse=True)
  print("排序为：")
  show_all()
def save_data():
  import json
  try:
      with open("student.json","w",encoding="utf-8") as f:
       json.dump(student,f,ensure_ascii=False,indent=4)
      print("已保存")
  except OSError:
    print("保存失败")
    return
  print("保存成功")
def load_data():
  import json
  try:
      with open("student.json","r",encoding="utf-8") as f:
       student[:] = json.load(f)
      print("已下载")
  except FileNotFoundError:
    print("不存在该文件")
    return
  except json.decoder.JSONDecodeError:
    print("文件内容损坏")
    return
  except OSError:
    print("读取失败")
    return
def menu():
    while True:
     print("1.添加学生")
     print("2.查看所有学生")
     print("3.查找学生")
     print("4.按成绩排序")
     print("5.保存文件")
     print("6.从文件读取")
     print("0.退出")
     choice = input("请选择(0-6):").strip()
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
  
menu() 
 
 