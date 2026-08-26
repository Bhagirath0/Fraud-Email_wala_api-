import os
import sys
from google import genai

# This hides the Google developer warning so your terminal stays clean
sys.stderr = open(os.devnull, 'w')

# Put your API key inside the quotes here!
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE"))

# Restore standard error output just in case of real crashes
sys.stderr = sys.__stderr__

print("\nSending request to Gemini...")

test_email = """
URGENT: Your bank account has been suspended!
Click here immediately to restore access: http://fake-bank-login-99.com
"""

# Call the model
response = client.models.generate_content(
    model='gemini-1.5-flash',
    contents=f"Analyze this email and tell me if it is a scam or safe in 2 sentences:\n{test_email}"
)

# THIS IS THE MOST IMPORTANT PART! We must print the result.
print("\n--- AI Response ---")
print(response.text)
print("-------------------\n")