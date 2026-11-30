student =[
 {"姓名":"小明","成绩":90},
 {"姓名":"小军","成绩":80},
 {"姓名":"小红","成绩":70}
]
def add_studen():
  name = input("姓名：").strip()
  score = input("成绩:").strip()
  student.append({"姓名":name,"成绩":score})
def show_all()
  if len(student) == 0:
    print("表内无信息")
    return
  print(f"{"姓名"}":<10,"成绩":<10")
        

  





def menu():
 while True:
  print("1.添加学生")
  print("2.查看所有学生")
  print("3.查找学生")
  print("4.按成绩排序")
  print("6.从文件读取")
  print("5.保存文件")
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
 
 