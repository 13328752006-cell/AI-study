# AI-study

安徽财经大学 数据计算及应用专业大二学生的 Python 编程基础学习记录。
按天记录从变量、数据类型到文件操作、JSON 处理的练习过程。

## 仓库内容

| 文件 | 主题 | 主要知识点 |
| --- | --- | --- |
| `day1.py` | 变量与数据类型 | 变量赋值、`type()`、f-string 格式化、`int()` / `float()` 类型转换 |
| `day2.py` | 字典与函数 | 嵌套字典取值、遍历、函数定义、文件读写、`json` 模块 |
| `day3.py` | 函数练习 | 判断奇偶、求最大值、JSON 序列化（与 day2 内容相近） |
| `day4.py` | 异常处理 | `try / except`、`FileNotFoundError`、`JSONDecodeError`、自动创建 JSON 文件 |
| `day5.py` | 文件与文件夹操作 | `os.listdir()`、`os.path`、按扩展名整理文件、交互式菜单 |
| `day6.py` | 文本统计工具 | 统计行数与词频、查找最长行、大小写转换、交互式菜单 |
| `day7.py` | 学生成绩管理（草稿） | 列表与字典、增删改查菜单、文件读写（day7.py 是学生成绩管理系统，支持添加、查看、查找、排序，
以及 JSON 保存、读取和基础异常处理。） |
| `hello.py` | 数据计算小练习 | 计算一组数据的平均值与方差 |

## 环境要求

- Python 3.8 及以上（代码使用了 f-string，需 Python 3.6+）
- 无需安装第三方库，全部使用 Python 标准库

## 如何克隆和运行

```bash
# 用 SSH 克隆（推荐，网络更稳定）
git clone git@github.com:13328752006-cell/AI-study.git
cd AI-study

# 运行某个练习
python day1.py
python hello.py
```

也可以用 HTTPS 克隆：

```bash
git clone https://github.com/13328752006-cell/AI-study.git
```

用 VS Code 打开仓库文件夹后，也可以直接点右上角运行按钮执行 `.py` 文件。

## 运行说明

- `day1.py` ～ `day4.py`、`hello.py` 可直接运行。
- `day5.py`、`day6.py` 是交互式菜单程序，运行后按提示输入数字选择功能；会在当前目录生成 `students.txt`、`data.json`、`note.txt` 等文件。
- 菜单程序会持续循环，输入对应的退出选项（如 `0`）结束。
- `day7.py` 是学生管理系统的未完成草稿，目前存在语法错误，仅供记录实现思路，暂不能直接运行。
- 建议在一个单独的文件夹中运行这些脚本，避免生成的数据文件混在项目目录里。

## 后续计划

- 完成 day7 学生管理系统的调试
- 加入数值分析课程作业（插值法、线性方程组求解等）
- 用 pandas / matplotlib 做财经数据分析小项目

## 作者

**13328752006-cell** — 安徽财经大学 数据计算及应用专业，记录编程基础学习过程。
