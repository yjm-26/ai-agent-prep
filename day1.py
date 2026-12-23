""""
scores = [85, 92, 58, 77]
print(scores[0])
print(scores[-1])
print(scores[1:3])
print(len(scores))
scores.append(100)
print(scores)
"""
"""
student = {"name":"张三","score":85,"city":"广州"}
print(student["name"])
student["score"] = 90
student["age"] = 20
print(student)
"""
"""
scores = [85, 92, 58, 77]
total = 0
pass_count = 0
max_score = scores[0]
for s in scores:
    total += s
    if s >= 60:
        pass_count += 1
    if s > max_score:
        max_score = s
avg = total / len(scores)
print("总分:", total)
print("平均分:", avg)
print("及格人数:", pass_count)
print("最高分:", max_score)
"""

tool_call = {
    "tool": "execute_sql",
    "arguments": {
        "sql": "SELECT * FROM orders",
        "limit": 5
    }
}
print(tool_call["tool"])
print(tool_call["arguments"]["sql"])
print(tool_call["arguments"]["limit"])
