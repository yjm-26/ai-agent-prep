import os
import requests

api_key = os.environ.get("LLM_API_KEY")

url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
model = "glm-4-flash"  # 如果这个不行，换成你控制台可用的如 glm-5.3-flash

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "model": model,
    "messages": [
        {"role": "user", "content": "什么是SQL？请用一句话回答"}
    ],
    "temperature": 0.3
}

r = requests.post(url, headers=headers, json=payload, timeout=30)
print("状态码:", r.status_code)
print("返回:", r.text)