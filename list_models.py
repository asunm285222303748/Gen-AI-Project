import google.generativeai as genai
import os

# Using the key provided by the user
api_key = "AIzaSyAV-ttceu481dNt612kzJ0p-XXmtSorxSA"
genai.configure(api_key=api_key)

print("Listing ALL available models...")
try:
    models = genai.list_models()
    print("--- Available Models ---")
    for m in models:
        print(f"Name: {m.name}")
        print(f"Methods: {m.supported_generation_methods}")
    print("--- End of List ---")
except Exception as e:
    print(f"Error: {e}")
