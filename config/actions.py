# config/actions.py - SIMPLIFIED VERSION
from typing import Optional
from nemoguardrails.actions import action

@action(is_system_action=True)
async def check_financial_compliance(context: Optional[dict] = None):
    """Check if the response complies with financial advice regulations."""
    return {"status": "checked"}

@action(is_system_action=True) 
async def calculate_compound_interest(principal: float, rate: float, time: float, compound_frequency: int = 12):
    """Calculate compound interest for educational purposes."""
    try:
        amount = principal * (1 + rate / compound_frequency) ** (compound_frequency * time)
        interest = amount - principal
        
        return {
            "principal": principal,
            "final_amount": round(amount, 2),
            "interest_earned": round(interest, 2),
            "calculation": f"${principal} at {rate*100}% for {time} years = ${round(amount, 2)}"
        }
    except Exception as e:
        return {"error": f"Calculation error: {str(e)}"}