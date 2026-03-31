# SecuFi Gap Analyzer - Context

## Scenario Description
You are building SecuFi's gap analyzer, an AI copilot that analyzes household financial data and flags protection gaps. Specifically, this is the **Emergency Fund & Life Cover Gap Analyzer**.

## Data Structures
The input is a JSON payload representing a "Household" and its "Members". 

### Input Schema Guidelines
- **Household**: 
  - `id` (string), `name` (string), `members` (list of Member objects).
- **Member**: 
  - `id` (string), `name` (string), `relation` (string: "self", "spouse", "son", "father", etc.)
  - `age` (int)
  - `is_earning` (boolean)
  - `annual_income` (int)
  - `monthly_expenses` (int)
  - `dependents` (int)
  - `bank_balances`: List of objects (`bank`: string, `account_type`: string, `balance`: int)
  - `life_insurance`: List of objects (`provider`: string, `type`: string: "term"|"endowment"|"ulip", `cover_amount`: int, `annual_premium`: int)

## Business Rules

### 1. Emergency Fund Calculation
- **Benchmark Formula**: `6 * (Sum of monthly_expenses for all members in the household)`
- **Liquid Savings Strategy**: Total emergency funds equal the sum of all `balance` amounts across **all members'** banking accounts. (Even an elderly non-earning father's savings account contributes to the household's liquid savings).
- **Status Evaluation**:
  - `adequate` if Total Liquid Savings >= Benchmark
  - `warning` if Total Liquid Savings > 0 but < Benchmark
  - `critical` if Total Liquid Savings is 0 or extremely low relative to the benchmark.

### 2. Life Cover Calculation
- **Applicability Rule**: Only calculate life cover gaps for earning members (`is_earning == True`). 
  - *Edge Case Note*: Do not calculate life insurance gaps for non-earning members (dependents, children, retirees).
- **Benchmark Formula**: `10 * annual_income`
- **Gap Calculation**: `Gap = Benchmark - (Sum of cover_amount in individual's life_insurance policies)`
  - *Edge Case Note*: If the Gap is <= 0, the member is fully covered. Ensure your gap is returned as a positive number or zero.

## Output Structure (JSON Gap Report)
Your code must return structured data modeled along these lines:
- `household_id` (string)
- `analysis_date` (string)
- `household_health_score` (int 0-100)
- `emergency_fund` object: `total_liquid_savings`, `total_monthly_expenses`, `required_amount`, `gap_amount`, `months_covered` (float), `severity`, `explanation` (plain-text summary).
- `life_cover` array: Each object for earning members includes `member_id`, `member_name`, `annual_income`, `required_cover`, `existing_cover`, `gap_amount`, `severity`, `explanation` (plain-text summary).
- `recommendations` array: 1-2 sentence plain-language actionable recommendations written to the family.

## Code Constraints
- Use Python.
- Use `pydantic` heavily to define rigid input and output schemas.
- Make the code clean, readable, typed, and well-tested.
