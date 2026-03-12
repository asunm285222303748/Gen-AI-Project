import google.generativeai as genai
import os

api_key = "AIzaSyAV-ttceu481dNt612kzJ0p-XXmtSorxSA"
genai.configure(api_key=api_key)

test_models = [
    "gemini-flash-latest",
    "gemini-1.5-pro",
    "gemini-1.5-flash-8b",
    "gemini-2.0-flash",
    "gemini-2.5-flash"
]

print("Testing available models...")
for model_name in test_models:
    try:
        print(f"Trying model: {model_name}...")
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Say hello!")
        print(f"✅ Success with {model_name}: {response.text.strip()}")
        break # Stop if one works
    except Exception as e:
        print(f"❌ Failed with {model_name}: {e}")
