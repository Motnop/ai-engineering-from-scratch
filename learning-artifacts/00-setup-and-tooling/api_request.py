import json
import urllib.request as request

request_body = {
    "model": "practice-model",
    "max_tokens": 100,
   "messages": [{
       "role": "user",
       "content": "Как дела?"
   }]
}

response_text = """
{
    "id": "practice-001",
    "content": [
        {
            "type": "text",
            "text": "Всё хорошо! Готов помочь."
        }
    ],
    "usage": {
        "input_tokens": 12,
        "output_tokens": 9
    }
}
"""

headers = {
    "Content-Type": "application/json"
}

request_body_text = json.dumps(request_body, ensure_ascii=False)
response = json.loads(response_text)
print(response["content"][0]["text"])
print(response["usage"]["output_tokens"])

# В байты
body_bytes = request_body_text.encode("utf-8")
req = request.Request(
    url="https://example.com/practice",
    data=body_bytes,
    headers=headers,
    method="POST"
)

print(req.full_url)
print(req.get_method())
print(req.data.decode("utf-8"))
