#!/bin/bash
num=$(ls *.txt 2>/dev/null | wc -l)
echo "当前目录txt文件数量：$num"
