from agents import Agent,OpenAIChatCompletionsModel,AsyncOpenAI,set_tracing_disabled
from output_guarrail import res_check
import os 
from dotenv import load_dotenv




load_dotenv()
set_tracing_disabled(disabled=True)


gemini_api_key =  os.getenv("GEMINI_API_KEY")



provider  = AsyncOpenAI(
    api_key= gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model = "gemini-2.0-flash",
    openai_client=provider
)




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