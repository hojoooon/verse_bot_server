from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import openai
import os
from dotenv import load_dotenv
import json
import re

load_dotenv(override=True)
openai.api_key = os.getenv("OPENAI_API_KEY")
print(os.getenv("OPENAI_API_KEY"))

app = FastAPI(title="Bible Verse Recommendation API")

class UserMessage(BaseModel):
    message: str

def extract_json(text: str):
    try:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
        else:
            return {"verse": "", "explanation": text.strip()}
    except Exception:
        return {"verse": "", "explanation": text.strip()}

@app.post("/recommend_verse")
async def recommend_verse(user_message: UserMessage):
    prompt = f"""
    사용자가 입력한 메시지를 기반으로, 그 상황에 가장 적합한 성경 구절과 간단한 설명을 JSON 형식으로 반환해주세요.
    사용자 메시지: "{user_message.message}"

    JSON 형식:
    {{
        "book_name": "성경 구절 (책 이름)",
        "chapter": "성경 구절 (장)",
        "section": "성경 구절 (절)",
        "verse": "성경 본문"
        "explanation": "간단한 설명"
    }}
    """

    try:
        client = openai.OpenAI(api_key=openai.api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "당신은 성경 구절 추천 전문가입니다."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=300
        )

        answer_text = response.choices[0].message.content.strip()
        result = extract_json(answer_text)
        return {"result": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
