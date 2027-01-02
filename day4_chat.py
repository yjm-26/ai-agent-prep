import os
import requests

api_key = os.environ.get("LLM_API_KEY")
if not api_key:
    raise RuntimeError("没有读到 LLM_API_KEY")

url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
model = "glm-4-flash"   # 也可以换成你平台实际可用的免费模型
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
messages = [
    {"role": "system","content": "你是一个简洁的中文助手"}
]
while True:
    user_input = input("你：").strip()
    if user_input.lower() in ("exit","quit"):
        print("退出对话")
        break
    messages.append({"role": "user",  "content": user_input})
    payload ={
        "model": model,
        "messages": messages,
        "temperature":0.3
    }
    try:
        r = requests.post(url, headers=headers, json=payload,timeout=30)
        print("状态码:",r.status_code)
        r.raise_for_status()
        data = r.json()
        answer = data["choices"][0]["message"]["content"]
        print("AI:",answer)
        messages.append({"role": "system", "content": answer})
    except requests.exceptions.HTTPError as e:
        print("HTTP 错误:", e)
        print("返回内容:", r.text)
    except requests.exceptions.Timeout:
        print("请求超时")
    except requests.exceptions.RequestException as e:
        print("请求失败:", e)