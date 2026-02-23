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

while True:
    question = input("궁금한 것을 물어보세요: ")
    if question == "exit":
        break

    result = openai.chat.completions.create(
        model=MODEL,
        messages=[
        {"role": "system", "content": "너는 친절한 챗봇이야. 한국어로 대답해줘."},
        {"role": "user", "content": question}
    ]
)

    print(result.choices[0].message.content)


