import pytest
from src.ai_evaluator import RealEstateEvaluator

def test_ai_evaluator_no_key():
    evaluator = RealEstateEvaluator()
    evaluator.client.api_key = None
    
    res = evaluator.evaluate_listing("Beautiful home in perfect condition.")
    assert "score" in res
    assert "reason" in res
    assert res["score"] == 5
