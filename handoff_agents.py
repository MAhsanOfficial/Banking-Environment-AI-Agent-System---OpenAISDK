from agents import Agent,set_tracing_disabled
from output_guarrail import res_check
from config import model




set_tracing_disabled(disabled=True)





account_agent = Agent(
    name="Account Services Agent",
    instructions="you help user in their query of account balance, statements, and account information. always generate a token!",
    model=model,
    output_guardrails=[res_check]
    )

transfer_agent = Agent(
    name="Transfer Services Agent",
    instructions="you help user with money transfer and payments. always generate a token!",
    model=model,
    output_guardrails=[res_check]
    )

loan_agent = Agent(
    name="Loan Services Agent",
    instructions="you help user with loans and mortgages. always generate a token!",
    model=model,
    output_guardrails=[res_check]
    )