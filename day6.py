import os
if not os.path.exists("note.txt"):
  with open("note.txt","w",encoding="utf-8") as f:
      f.write("""python is fun
      i am learning python
python python python
hello world""")
def count_lines(filename):
      with open(filename,"r",encoding="utf-8") as f: 
      
        line = f.readlines()
      print(f"总行数：{len(line)}")
def count_word(filename,word):
    with open(filename,"r",encoding="utf-8") as f:
        content = f.read()
    count = content.count(word)
    print(f"出现了{count}次")
def longest_line(filename):
    with open(filename,"r",encoding="utf-8") as f:
        lines = f.readlines()
    longest = ""
    for line in lines:
        if len(line) > len(longest):
           longest = line
    print(f"最长的是{longest.strip()}")
 
def to_upper(filename):
    with open(filename,"r",encoding="utf-8") as f:
        content = f.read()
    new_name = filename.replace(".txt","_upper.txt")
    with open(new_name,"w",encoding="utf-8") as f:
        f.write(content.upper())
        print("已完成大写")
    
def file_mannager():
  
  while True:
    print("1.数行数")
    print("2.数单词")
    print("3.找最长的行")
    print("4.转大写")
    choice = input("请输入你的选择(1/2/3/4):").strip()
    if choice == "1":
        count_lines("note.txt")
            
    elif choice == "2":
        word = input("要查哪个单词：").strip()
        count_word("note.txt",word)
        
    elif choice == "3":
        longest_line("note.txt")
        
    elif choice == "4":
        to_upper("note.txt")
        print("已完成")
 
file_mannager()