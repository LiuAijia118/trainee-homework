# 第 2 周 · Python 入门

截止：2026-12-16 23:59（北京时间）

## 要交什么

一个 Python 脚本：读一个 JSON 通讯录文件，按部门统计人数后打印出来。

- 脚本和你用来测试的 JSON 文件都放在这里
- 在下面贴一次运行的输出

count_dept.py

import json
from collections import defaultdict

def count_by_department(file_path):
    dept_count = defaultdict(int)
    with open(file_path, 'r', encoding="utf-8") as f:
        data = json.load(f)
        for item in data:
            dept = item.get("dept", "未知部门")
            dept_count[dept] += 1
    return dept_count

if __name__ == "__main__":
    result = count_by_department("contact.json")
    print("===== 部门人数统计 =====")
    for dept, num in result.items():
        print(f"{dept}: {num} 人")

contact.json

[
    {"name":"Eleven","dept":"IT"},
    {"name":"Mike","dept":"HR"},
    {"name":"Dustin","dept":"IT"},
    {"name":"Will","dept":"HR"},
    {"name":"Lucas","dept":"IT"}
]
planintext

PS D:\github desk\trainee-homework\week02> & 'D:\python view\python.exe' 'd:\github desk\trainee-homework\week02\count
===== 部门人数统计 =====
IT: 3 人
HR: 2 人
## 我的说明

（在这里写你做了什么、怎么运行、遇到了什么问题）
1.建通讯录contact.json,用其统计各部门人数
2.写python脚本count_dept.py，运行得出结果
问题：
运行过程中频繁报错，自检后发现是文件路径问题
写json脚本第一次用的’，报错检查发现要求”
