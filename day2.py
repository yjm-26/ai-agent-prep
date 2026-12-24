"""
with open("test.txt","w",encoding="utf-8") as f:
    f.write("第一行\n第二行\n")
with open("test.txt","r",encoding="utf-8") as f:
    content = f.read()
    print(content)
"""
"""
import json
data = {"tool": "execute_sql", "arguments": {"sql": "SELECT * FROM orders", "limit": 5}}

json_str = json.dumps(data,ensure_ascii=False)
print(json_str)

parsed = json.loads(json_str)
print(parsed["arguments"]["sql"])

with open("tool_call.json","w",encoding="utf-8")as f:
    json.dump(data,f,ensure_ascii=False,indent=2)
with open("tool_call.json","r",encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["tool"])
"""
"""
try:
    with open("not_exist.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("文件不存在，已跳过")
"""
"""
import json
bad_json = '{"tool": "execute_sql"'
try:
    data = json.loads(bad_json)
except json.JSONDecodeError as e:
    print("JSON 格式错误:", e)
"""

import utils
print(utils.is_pass(85))
print(utils.is_pass(50))


