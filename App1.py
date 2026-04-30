import os
import asyncio
import resend

from dotenv import load_dotenv
from agents import Agent, Runner, trace, function_tool

# =========================
# LOAD ENV
# =========================
load_dotenv(override=True)

resend.api_key = os.getenv("RESEND_API_KEY")

# =========================
# EMAIL TOOL
# =========================
@function_tool
def send_email(body: str):
    response = resend.Emails.send({
        "from": "onboarding@resend.dev",
        "to": "dgfilo123@gmail.com",
        "subject": "Sales Email",
        "html": body
    })

    print("\n📨 Email sent successfully")
    return {"status": "sent", "response": response}


# =========================
# SALES AGENTS (TOOLS)
# =========================
instructions1 = "You write professional cold emails."
instructions2 = "You write funny engaging cold emails."
instructions3 = "You write short concise cold emails."

sales_agent1 = Agent("Professional Agent", instructions1, model="gpt-4o-mini")
sales_agent2 = Agent("Funny Agent", instructions2, model="gpt-4o-mini")
sales_agent3 = Agent("Short Agent", instructions3, model="gpt-4o-mini")


# Convert agents → tools
tool1 = sales_agent1.as_tool("professional_email", "Write a professional cold email")
tool2 = sales_agent2.as_tool("funny_email", "Write a funny cold email")
tool3 = sales_agent3.as_tool("short_email", "Write a short cold email")


# =========================
# SALES MANAGER (BRAIN)
# =========================
instructions = """
You are a Sales Manager at ComplAI.

Your task:
1. Use ALL tools to generate 3 different cold emails.
2. Compare them carefully.
3. Pick the BEST email.
4. Send ONLY ONE email using send_email tool.

RULES:
- You MUST use tools (do not write emails yourself).
- You MUST call all 3 email tools.
- You MUST call send_email exactly once.
"""


sales_manager = Agent(
    name="Sales Manager",
    instructions=instructions,
    tools=[tool1, tool2, tool3, send_email],
    model="gpt-4o-mini"
)


# =========================
# MAIN
# =========================
async def main():

    message = "Send a cold sales email to Dear CEO for a SOC2 AI SaaS product"

    with trace("Cold Email Tool-Based Pipeline"):

        print("🚀 Running Sales Manager...\n")

        result = await Runner.run(sales_manager, message)

        print("\n🏆 FINAL RESULT:\n")
        print(result.final_output)


# =========================
# RUN
# =========================
if __name__ == "__main__":
    asyncio.run(main())