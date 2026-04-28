from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()
client=Groq(api_key=os.getenv("GROQ_API_KEY"))
def review_code(code,language='Python'):
    prompt = f"""
    You are an expert code reviewer. Review the following {language} code and provide:
    
    1. **Bugs** — Any bugs or errors you find
    2. **Security Issues** — Any security vulnerabilities
    3. **Performance** — Performance improvements possible
    4. **Better Approach** — Cleaner way to write this code
    5. **Overall Rating** — Rate the code out of 10
    
    Code to review:
    ```{language}
        {code}
    ```
    
    Be specific and actionable. Give line numbers where possible.
    """
    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",

        messages=[
            {"role": "system", "content": "You are a helpful assistant that reviews code and provides feedback."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content

