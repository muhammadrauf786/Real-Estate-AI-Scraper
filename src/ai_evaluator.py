import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class RealEstateEvaluator:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def evaluate_listing(self, description):
        if not self.client.api_key:
            print("Warning: OPENAI_API_KEY not set. Returning default scores.")
            return {"score": 5, "reason": "No API key"}

        prompt = f"""
        You are an expert real estate investor analyzing a property description.
        Evaluate this property on a scale of 1 to 10 for investment potential (fixer-upper, motivated seller, high rental yield).
        1 = Terribly priced, no motivated seller, bad investment.
        10 = "Must sell", "as-is", "handyman special", highly motivated.
        
        Property Description:
        "{description}"
        
        Return exactly a JSON object with keys:
        - "score": (integer 1-10)
        - "reason": (short 1 sentence reason)
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            return {
                "score": int(result.get("score", 5)),
                "reason": result.get("reason", "Unknown")
            }
        except Exception as e:
            print(f"Error evaluating listing: {e}")
            return {"score": 0, "reason": "Error during evaluation"}
