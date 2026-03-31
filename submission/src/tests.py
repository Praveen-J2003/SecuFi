import pytest
from .models import Household, Member, BankBalance, LifeInsurance
from .analyzer import analyze_gaps

def test_sharma_family():
    household_data = {
        "id": "sharma-family",
        "name": "Sharma Household",
        "members": [
            {
                "id": "m1",
                "name": "Rajesh Sharma",
                "relation": "self",
                "age": 42,
                "is_earning": True,
                "annual_income": 1800000,
                "monthly_expenses": 65000,
                "dependents": 3,
                "bank_balances": [
                    {"bank": "HDFC Bank", "account_type": "savings", "balance": 185000},
                    {"bank": "SBI", "account_type": "savings", "balance": 62000}
                ],
                "life_insurance": [
                    {"provider": "HDFC Life", "type": "term", "cover_amount": 5000000, "annual_premium": 12500},
                    {"provider": "LIC", "type": "endowment", "cover_amount": 1000000, "annual_premium": 45000}
                ]
            },
            {
                "id": "m2",
                "name": "Priya Sharma",
                "relation": "spouse",
                "age": 38,
                "is_earning": True,
                "annual_income": 960000,
                "monthly_expenses": 40000,
                "dependents": 2,
                "bank_balances": [
                    {"bank": "ICICI Bank", "account_type": "savings", "balance": 94000}
                ],
                "life_insurance": []
            },
            {
                "id": "m3",
                "name": "Arjun Sharma",
                "relation": "son",
                "age": 16,
                "is_earning": False,
                "annual_income": 0,
                "monthly_expenses": 15000,
                "dependents": 0,
                "bank_balances": [],
                "life_insurance": []
            },
            {
                "id": "m4",
                "name": "Suman Sharma",
                "relation": "father",
                "age": 68,
                "is_earning": False,
                "annual_income": 0,
                "monthly_expenses": 20000,
                "dependents": 0,
                "bank_balances": [
                    {"bank": "PNB", "account_type": "savings", "balance": 340000}
                ],
                "life_insurance": []
            }
        ]
    }
    
    household = Household(**household_data)
    report = analyze_gaps(household)
    
    assert report.household_id == "sharma-family"
    
    # 1. Emergency Fund asserts
    assert report.emergency_fund.total_liquid_savings == 681000
    assert report.emergency_fund.total_monthly_expenses == 140000
    assert report.emergency_fund.required_amount == 840000
    assert report.emergency_fund.gap_amount == 159000
    assert report.emergency_fund.months_covered == 4.9
    assert report.emergency_fund.severity == "warning"
    
    # 2. Life Cover asserts (Should only have 2 for the earning members)
    assert len(report.life_cover) == 2
    
    rajesh_status = next(lc for lc in report.life_cover if lc.member_name == "Rajesh Sharma")
    assert rajesh_status.required_cover == 18000000
    assert rajesh_status.existing_cover == 6000000
    assert rajesh_status.gap_amount == 12000000
    assert rajesh_status.severity == "critical"
    
    priya_status = next(lc for lc in report.life_cover if lc.member_name == "Priya Sharma")
    assert priya_status.required_cover == 9600000
    assert priya_status.existing_cover == 0
    assert priya_status.gap_amount == 9600000
    assert priya_status.severity == "critical"
    
    # Check that recommendations and score generated correctly
    assert report.household_health_score < 100
    assert len(report.recommendations) > 0


def test_adequate_family():
    household_data = {
        "id": "adequate-family",
        "name": "Adequate Household",
        "members": [
            {
                "id": "m1",
                "name": "Adequate Earner",
                "relation": "self",
                "age": 30,
                "is_earning": True,
                "annual_income": 1000000,
                "monthly_expenses": 50000,
                "dependents": 1,
                "bank_balances": [
                    {"bank": "Bank", "account_type": "savings", "balance": 400000}
                ],
                "life_insurance": [
                    {"provider": "Insurer", "type": "term", "cover_amount": 10000000, "annual_premium": 10000}
                ]
            }
        ]
    }
    
    household = Household(**household_data)
    report = analyze_gaps(household)
    
    assert report.emergency_fund.severity == "adequate"
    assert report.emergency_fund.gap_amount == 0
    assert len(report.life_cover) == 1
    assert report.life_cover[0].severity == "adequate"
    assert report.life_cover[0].gap_amount == 0
    assert report.household_health_score == 100
    assert "Great job" in report.recommendations[0]


def test_edge_case_elderly_zero_income():
    # Only one elderly member, zero income, 
    # High savings (so emergency adequate), but no life insurance.
    # Expect: No life cover status generated (since is_earning=False)
    household_data = {
        "id": "retiree-household",
        "name": "Retiree Household",
        "members": [
            {
                "id": "m1",
                "name": "Elderly Man",
                "relation": "self",
                "age": 75,
                "is_earning": False,
                "annual_income": 0,
                "monthly_expenses": 30000,
                "dependents": 0,
                "bank_balances": [
                    {"bank": "Bank", "account_type": "fd", "balance": 1000000}
                ],
                "life_insurance": []
            }
        ]
    }
    
    household = Household(**household_data)
    report = analyze_gaps(household)
    
    assert report.emergency_fund.months_covered > 6.0
    assert report.emergency_fund.severity == "adequate"
    assert len(report.life_cover) == 0  # Crucial edge case, non earner skipped
    assert report.household_health_score == 100

