def compound_interest(principal: float, rate: float, years: int) -> float:
    """Calculate the value of an investment after compounding annually."""
    return principal * (1 + rate) ** years
