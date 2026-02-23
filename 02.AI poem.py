import openai

ENDPOINT = "https://skt-hands-on-labs-001.openai.azure.com"
API_KEY = "YOUR_API_KEY_HERE"
API_TYPE = "azure"
API_VERSION = "2024-12-01-preview"
MODEL = "gpt-4.1-mini"

openai.azure_endpoint = ENDPOINT
openai.api_key = API_KEY
openai.api_type = API_TYPE
openai.api_version = API_VERSION

print("Welcome AI Poem!")
print("-" * 50)

while True:
    subject = input("시의 주제를 입력하세요: ")
    if subject.strip().lower() == "exit":
        break

    content = input("시의 내용을 입력하세요: ")

    result = openai.chat.completions.create(
        model=MODEL,
        messages=[
        {"role": "system", "content": "너는 시인이야. 내가 준 주제를 가지고 시를 써줘."},
        {"role": "user", "content": subject + "를 주제로" + content + "를 내용으로 시를 써줘."}
    ], 
    temperature=1, 
    max_tokens=500
    )

    print(result.choices[0].message.content)


