import os
def list_files(folder_path):
    items = os.listdir(folder_path)
    for item in items:
     full_path =os.path.join(folder_path,item)
    if os.path.isfile(full_path):
      print(f"文件：{item}")
    else:
      print(f"文件夹：{item}")

def organize_files(folder_path):
   items = os.listdir(folder_path)
   for item in items:
      full_path = os.path.join(folder_path,item)
      if not os.path.isfile(full_path): 
         continue
      _,ext = os.path.splitext(item)
      ext = ext[1:].lower()
      if ext in ("py","txt"):
       target_dir = os.path.join(folder_path,ext+"_files")
      target_path = os.path.join(target_dir,item)
      if os.path.exists(target_dir):
         os.rename(full_path,target_path)
      else:
         os.mkdir(target_dir)
         os.rename(full_path,target_path)
      
        

def file_manager():
   folder_path ="."
   while True:
       print("1.列出当前文件夹内容")
       print("2.自动整理.py和.txt文件")
       print("0.退出程序")
       choice = input("请输入你的选择(0/1/2):").strip()
       if choice == "1":
         list_files(folder_path)
       elif choice == "2":
         organize_files(folder_path)
         print("已完成")
       elif choice == "0":
         break