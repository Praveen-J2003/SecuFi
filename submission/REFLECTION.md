# Reflection Log - SecuFi Gap Analyzer

### 1. What the AI got right on the first pass
The AI was exceptionally good at generating the **Pydantic models** (`src/models.py`) with appropriate field types and constraints (e.g., `ge=0` for financial values). It correctly identified the nested relationship between Household, Members, Bank Balances, and Insurance Policies. The core mathematical logic for the Sharma family (liquid savings = 681k, expenses = 140k) was calculated correctly on the first attempt based on the detailed requirements provided in the context file.

### 2. What the AI got wrong, and how did I fix it?
Despite a strong start, there were a few specific areas where the AI required manual correction:
-   **Life Cover for Non-Earners**: On the first pass, the AI generated `LifeCoverStatus` objects for all members, including Arjun (the 16-year-old son) and Suman (the elderly father). I had to explicitly modify the loop in `src/analyzer.py` to check `if member.is_earning:` before appending to the results.
-   **Pydantic Type Mismatch**: The AI originally suggested `analysis_date: date` in the `GapReport` model, but since the output was expected as JSON, it caused a serialization error when returning the final dictionary. I updated the type to `str` and used `date.today().isoformat()` in the analyzer to ensure the output was JSON-serializable.
-   **Recalculation Logic**: The AI initially forgot to handle the "months_covered" edge case where monthly expenses might be zero (to avoid a `ZeroDivisionError`). I added a guard clause `if total_monthly_expenses > 0:` to the analyzer.
-   **Severity Thresholds**: The AI's original severity calculation was too binary (pass/fail). I refined it to include a `warning` state when gaps were under 50% of the requirement, ensuring a more nuanced report for the user.

### 3. What would I do differently next time?
If I were to run this task again, I would improve my **CONTEXT.md** by:
-   **Explicitly defining the Null/Zero case**: Specifically stating how to handle a household with zero total expenses.
-   **Schema Strictness**: Including a JSON schema for the return type in the context file itself would have prevented the Pydantic serialization issues I encountered.
-   **Unit Test Definitions**: I would prompt the AI to generate the `tests.py` *before* the analyzer. This "test-driven" prompting usually leads to better boundary-case handling in the final logic.

### 4. Which AI tool did I use, and why?
I used **Gemini 3.1 Pro (High)** and briefly switched to **Antigravity (AI Coding Assistant)** for execution. Gemini has an excellent context window and handles complex financial logic prompts with high reasoning quality, making it ideal for the initial engineering spec (Part A). I chose to stay within the unified agent interface for all parts to maintain a consistent "state" and ensure the source code stayed in sync with the prompts.
