from google import genai

client = genai.Client(
    api_key="API key "
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="""
Analyze these security logs.

192.168.1.10 LOGIN_FAILED
192.168.1.10 LOGIN_FAILED
192.168.1.10 LOGIN_FAILED

Provide:

1. Threat Summary
2. Severity
3. Attack Type
4. Recommendations
"""

)

print(response.text)
