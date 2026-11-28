import google.generativeai as genai

API_KEY = "API key"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("models/gemini-1.5-flash")

response = model.generate_content("Hello")

print(response.text)
