import pydantic
from datetime import date
from typing import List, Dict

from .models import Household, GapReport, EmergencyFundStatus, LifeCoverStatus, SeverityLevel

def analyze_gaps(household: Household) -> GapReport:
    # 1. Emergency Fund Calculation
    total_liquid_savings = sum(
        acc.balance for member in household.members for acc in member.bank_balances
    )
    total_monthly_expenses = sum(member.monthly_expenses for member in household.members)
    
    emergency_required = 6 * total_monthly_expenses
    emergency_gap = max(0, emergency_required - total_liquid_savings)
    
    months_covered = 0.0
    if total_monthly_expenses > 0:
        months_covered = round(total_liquid_savings / total_monthly_expenses, 1)

    if emergency_gap == 0:
        emergency_severity: SeverityLevel = "adequate"
        emergency_explanation = f"Your family has adequate emergency savings covering {months_covered} months."
    elif total_liquid_savings > 0:
        emergency_severity: SeverityLevel = "warning"
        emergency_explanation = (
            f"Your family has about {months_covered} months of expenses covered. "
            f"The recommended buffer is 6 months. You're short by approximately ₹{emergency_gap:,.0f}."
        )
    else:
        emergency_severity: SeverityLevel = "critical"
        emergency_explanation = "You currently have no liquid savings for emergencies. It is highly recommended to build a 6-month buffer."

    emergency_status = EmergencyFundStatus(
        total_liquid_savings=total_liquid_savings,
        total_monthly_expenses=total_monthly_expenses,
        required_amount=emergency_required,
        gap_amount=emergency_gap,
        months_covered=months_covered,
        severity=emergency_severity,
        explanation=emergency_explanation
    )

    # 2. Life Cover Calculation
    life_covers: List[LifeCoverStatus] = []
    
    for member in household.members:
        if member.is_earning:
            required_cover = 10 * member.annual_income
            existing_cover = sum(policy.cover_amount for policy in member.life_insurance)
            gap_amount = max(0, required_cover - existing_cover)
            
            if gap_amount == 0:
                severity: SeverityLevel = "adequate"
                explanation = f"{member.name} has adequate life cover."
            elif existing_cover == 0:
                severity: SeverityLevel = "critical"
                explanation = (f"{member.name} has no life insurance at all. With {member.dependents} dependents "
                               f"and ₹{member.annual_income:,.0f} annual income, a term plan of at least "
                               f"₹{required_cover:,.0f} is recommended.")
            else:
                severity: SeverityLevel = "warning"
                if gap_amount > required_cover * 0.5:
                    severity = "critical"
                explanation = (f"{member.name} has ₹{existing_cover:,.0f} in life cover but needs approximately "
                               f"₹{required_cover:,.0f} (10× their annual income). The gap is ₹{gap_amount:,.0f}.")
            
            life_covers.append(
                LifeCoverStatus(
                    member_id=member.id,
                    member_name=member.name,
                    annual_income=member.annual_income,
                    required_cover=required_cover,
                    existing_cover=existing_cover,
                    gap_amount=gap_amount,
                    severity=severity,
                    explanation=explanation
                )
            )

    # 3. Recommendations & Scoring
    recommendations = []
    health_score = 100
    
    if emergency_status.severity == "critical":
        health_score -= 30
        recommendations.append("Top priority: Start building an emergency fund immediately using a recurring deposit or liquid mutual fund.")
    elif emergency_status.severity == "warning":
        health_score -= 15
        recommendations.append(f"Your emergency fund is short by ₹{emergency_status.gap_amount:,.0f}. Try creating a monthly savings discipline to close this gap.")
        
    for lc in life_covers:
        if lc.severity == "critical":
            health_score -= 25
            if lc.existing_cover == 0:
                recommendations.append(f"Top priority: {lc.member_name} currently has zero life cover. A pure term insurance plan is the most cost-effective way to close this gap.")
            else:
                recommendations.append(f"{lc.member_name}'s life cover gap of ₹{lc.gap_amount:,.0f} is substantial. Consider a top-up term plan.")
        elif lc.severity == "warning":
            health_score -= 10
            recommendations.append(f"Consider increasing {lc.member_name}'s life cover by ₹{lc.gap_amount:,.0f} to fully protect your family's standard of living.")

    if not recommendations:
        recommendations.append("Great job! Your family is well protected, and there are no immediate financial gaps.")

    health_score = max(0, health_score)

    return GapReport(
        household_id=household.id,
        analysis_date=date.today().isoformat(),
        household_health_score=health_score,
        emergency_fund=emergency_status,
        life_cover=life_covers,
        recommendations=recommendations
    )
