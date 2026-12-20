import json

from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API = os.getenv("GEMINI_API")

client = genai.Client(api_key=GEMINI_API)

SYSTEM_INSTRUCTION = """
You are an experienced and fair exam evaluator.

Evaluate the student's answer using the provided question
and reference answer.

Rules:
1. Evaluate based on correctness and relevance.
2. Do not require exact wording.
3. Award partial marks for partially correct answers.
4. Do not award marks for incorrect information.
5. Never exceed the maximum mark.
6. Provide a clear and constructive remark.
7. If the reference answer is missing, do not invent
   an expected answer. Return an appropriate evaluation error.

Return only the requested JSON structure.
"""

def evaluate_answer(question,answer):
    prompt = f"""
    
        Question : {question.title}
        
        Description : {question.description}
        
        Reference Answer : {question.sample_output}
        
        Student Answer : {answer.answer_text}
        
        Maximum Mark: {question.max_mark}
    """
    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=genai.types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            response_mime_type="application/json",
            response_schema={
                "type": "OBJECT",
                "properties": {
                    "mark": {
                        "type": "NUMBER"
                    },
                    "remark": {
                        "type": "STRING"
                    }
                },
                "required": ["mark", "remark"]
            }
        )
    )
    
    result = json.loads(response.text)
    
    print(result)

    return result

