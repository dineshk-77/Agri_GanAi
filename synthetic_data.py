import random

def generate_yield_projection(crop: str, acres: int):
    base_yield = {
        "rice": 2.5,
        "maize": 3.1,
        "wheat": 2.0
    }
    yield_per_acre = base_yield.get(crop.lower(), 2.0)
    variation = random.uniform(-0.3, 0.3)
    total_yield = round((yield_per_acre + variation) * acres, 2)
    return {
        "crop": crop,
        "acres": acres,
        "expected_yield_tons": total_yield,
        "profit_estimate": f"₹{round(total_yield * 15000)}"
    }
