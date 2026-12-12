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



