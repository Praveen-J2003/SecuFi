from typing import List, Literal, Optional
from pydantic import BaseModel, Field
from datetime import date

# ==========================================
# Input Models
# ==========================================

class BankBalance(BaseModel):
    bank: str
    account_type: str
    balance: int = Field(ge=0, description="Current balance in the account")

class LifeInsurance(BaseModel):
    provider: str
    type: Literal["term", "endowment", "ulip"]
    cover_amount: int = Field(ge=0)
    annual_premium: int = Field(ge=0)

class Member(BaseModel):
    id: str
    name: str
    relation: str
    age: int = Field(ge=0)
    is_earning: bool
    annual_income: int = Field(ge=0)
    monthly_expenses: int = Field(ge=0)
    dependents: int = Field(ge=0)
    bank_balances: List[BankBalance] = Field(default_factory=list)
    life_insurance: List[LifeInsurance] = Field(default_factory=list)

class Household(BaseModel):
    id: str
    name: str
    members: List[Member]

# ==========================================
# Output Models
# ==========================================

SeverityLevel = Literal["adequate", "warning", "critical"]

class EmergencyFundStatus(BaseModel):
    total_liquid_savings: int
    total_monthly_expenses: int
    required_amount: int
    gap_amount: int
    months_covered: float
    severity: SeverityLevel
    explanation: str

class LifeCoverStatus(BaseModel):
    member_id: str
    member_name: str
    annual_income: int
    required_cover: int
    existing_cover: int
    gap_amount: int
    severity: SeverityLevel
    explanation: str

class GapReport(BaseModel):
    household_id: str
    analysis_date: str
    household_health_score: int = Field(ge=0, le=100)
    emergency_fund: EmergencyFundStatus
    life_cover: List[LifeCoverStatus]
    recommendations: List[str]
