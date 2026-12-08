# 第 1 周 · 命令行与 Git

截止：2026-12-09 23:59（北京时间）

## 要交什么

一个 shell 脚本：统计某个文件夹里有多少个 `.txt` 文件。

- 脚本文件放在这里，比如 `count_txt.sh`
#!/bin/bash
num=$(ls *.txt 2>/dev/null | wc -l)
echo "当前目录txt文件数量：$num"
- 在下面写清楚怎么运行、运行结果是什么
$ ls
count_txt.sh*  README.md
$ chmod +x count_txt.sh

Lenovo@LAPTOP-F4SOI4DM UCRT64 /d/github desk/trainee-homework/week01 (main)
$ ./count_txt.sh
当前目录txt文件数量：0

## 我的说明

（在这里写你做了什么、怎么运行、遇到了什么问题）
填写count_txt.sh脚本统计txt数量
ls运行目录
chmod +x开启执行权限
./运行得出结果
问题:缺少空格导致报错、页面不熟悉、标点有时会误用全角
