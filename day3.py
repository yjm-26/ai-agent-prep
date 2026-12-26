"""
import requests
url = "https://api.github.com/users/octocat"
try:
    r = requests.get(url,timeout=10)
    print("状态码:",r.status_code)
    r.raise_for_status()
    data = r.json()
    print("类型:",type(data))
    print("login:",data["login"])
    print("public_repos:",data["public_repos"])
except requests.exceptions.Timeout:
    print("请求超时")
except requests.exceptions.HTTPError as e:
    print("HTTP 错误:", e)
except requests.exceptions.RequestException as e:
    print("请求失败:", e)
"""
"""
import requests
url = "https://httpbin.org/post"
headers = {
    "Content-Type": "application/json"
}
payload = {
    "tool": "execute_sql",
    "arguments": {
        "sql": "SELECT * FROM orders",
        "limit": 5
    }
}
try:
    r = requests.post(url,headers=headers,json=payload,timeout=10)
    print("状态码:",r.status_code)
    r.raise_for_status()
    data = r.json()
    print("返回类型:",type(data))
    print("服务器收到的json:",data["json"])
    print("取tool:",data["json"]["tool"])
    print("取sql:",data["json"]["arguments"]["sql"])
except requests.exceptions.RequestException as e:
    print("请求失败:", e)
"""

import os
import requests

api_key = os.environ.get("LLM_API_KEY")
if not api_key:
    raise RuntimeError("没有读到 LLM_API_KEY")
url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
model = "glm-4.7-flash"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
payload = {
    "model": model,
    "messages": [
        {"role": "system", "content": "你是一个简洁的助手"},
        {"role": "user", "content": "用一句话解释什么是SQL"}
    ],
    "temperature": 0.3
}
try:
    r =requests.post(url,headers=headers,json=payload,timeout=30)
    print("状态码：",r.status_code)
    r.raise_for_status()
    data = r.json()
    print("返回类型:",type(data))
    print("choices类型:",type(data["choices"]))
    print("回答:",data["choices"][0]["message"]["content"])
except requests.exceptions.HTTPError as e:
    print("HTTP 错误:", e)
    print("返回内容:", r.text)
except requests.exceptions.Timeout:
    print("请求超时")
except requests.exceptions.RequestException as e:
    print("请求失败:", e)



