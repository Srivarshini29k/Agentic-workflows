
from google import genai

# Enter your Gemini API key
API_KEY = ""

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


# Sample email
email = """
Hello,

I purchased a laptop from your store last week.
Unfortunately, the laptop is not turning on.
I would like you to resolve this issue as soon as possible.

Thank you.
"""


# PROMPT 1: Email Classification
prompt1 = f"""
You are an email classification assistant.

Classify the following email into exactly one category:
Complaint, Enquiry, Request, Feedback.

Email:
{email}

Return only the category name.
"""

response1 = client.models.generate_content(
    model=MODEL,
    contents=prompt1
)

classification = response1.text.strip()

print("EMAIL CLASSIFICATION")
print("Category:", classification)


# PROMPT 2: Information Extraction
prompt2 = f"""
You are an email information extraction assistant.

The email has already been classified as: {classification}

Extract:
1. Main subject or product involved
2. Main issue or purpose
3. Expected action from the sender

Email:
{email}

Present the extracted information clearly.
"""

response2 = client.models.generate_content(
    model=MODEL,
    contents=prompt2
)

extracted_info = response2.text.strip()

print("\nINFORMATION EXTRACTION")
print(extracted_info)


# PROMPT 3: Email Response Generation
prompt3 = f"""
You are a professional email response assistant.

Generate an appropriate email reply using the following information.

Original Email:
{email}

Email Category:
{classification}

Extracted Information:
{extracted_info}

Instructions:
1. Use a polite and professional tone.
2. Address the sender's concern.
3. Keep the reply clear and concise.
4. Do not invent actions or claim that an action has already been completed.
5. Include an appropriate greeting and closing.

Generate the reply:
"""

response3 = client.models.generate_content(
    model=MODEL,
    contents=prompt3
)

generated_reply = response3.text.strip()

print("\nGENERATED EMAIL REPLY")
print("---------------------")
print(generated_reply)
