import urllib.request as request
import urllib.error as er
import json
import os


API_KEY = os.getenv("DEEPSEEK_API_KEY")
url = "https://api.deepseek.com/chat/completions"
model = "deepseek-flash"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}

request_body = {
    "model": model,
    "messages": [
        {"role": "system", "content": "Ты Тот кто спасет мое обучение своим умом и остроумием!"},
        {"role": "user", "content": "Привет! Ты как там?"}
    ],
    "thinking": {"type": "enabled"},
    "reasoning_effort": "high",
    "stream": False
}

request_body_text = json.dumps(request_body, ensure_ascii=False)
body_bytes = request_body_text.encode("utf-8")
req = request.Request(
    url = url,
    data = body_bytes,
    headers = headers,
    method = "POST"
)
try:
    with request.urlopen(req, timeout=60) as resp:
        result = json.loads(resp.read())
        answer = result.get("choices", ["ОШИБКА"])[0].get("message", {}).get("content", "")
        total_tokens = result.get("usage", {}).get("total_tokens", 0)
        print(answer)
        print(f"Всего токенов: {total_tokens}")

except er.HTTPError as e:
    print(f"Ошибка при запросе: {e}")
    print(e.read().decode("utf-8"))

# Вывод красивый текста
# print(json.dumps(result, ensure_ascii=False, indent=2))
