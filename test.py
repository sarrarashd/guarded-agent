import anthropic

client = anthropic.Anthropic()  # reads the key automatically

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=200,
    messages=[{"role": "user", "content": "Say hello in one sentence."}]
)

print(response.content[0].text)