import google.generativeai as genai
import os

api_key = "AIzaSyAV-ttceu481dNt612kzJ0p-XXmtSorxSA"
genai.configure(api_key=api_key)

print("Listing all models and their methods:")
try:
    models = genai.list_models()
    for m in models:
        print(f"- {m.name} | Methods: {m.supported_generation_methods}")
except Exception as e:
    print(f"Error: {e}")
