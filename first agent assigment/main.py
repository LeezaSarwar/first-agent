from typing import Optional
from pydantic import BaseModel
import sys

# ---------- User Context Model ----------
class UserContext(BaseModel):
    name: str
    is_premium_user: bool
    issue_type: Optional[str] = ""

# ---------- Tools ----------
class Tool:
    def __init__(self, name, func, is_enabled=lambda ctx: True):
        self.name = name
        self.func = func
        self.is_enabled = is_enabled

    def invoke(self, context: UserContext):
        print(f"[Tool Execution] Running `{self.name}()`...")
        return self.func(context)

# Tool implementations
def refund(context: UserContext):
    return f"✅ Refund initiated for user {context.name}."

def restart_service(context: UserContext):
    return f"🔧 Service restarted successfully for {context.name}."

def get_faq(context: UserContext):
    return "📄 Here are some FAQs:\n- How to reset password\n- How to check usage\n- How to contact support"

# Tool instances with is_enabled logic
refund_tool = Tool(
    "refund",
    refund,
    is_enabled=lambda ctx: ctx.get("is_premium_user", False)
)

restart_tool = Tool(
    "restart_service",
    restart_service,
    is_enabled=lambda ctx: ctx.get("issue_type") == "technical"
)

faq_tool = Tool(
    "get_faq",
    get_faq,
    is_enabled=lambda ctx: True
)

# ---------- Agents ----------
class Agent:
    def __init__(self, name, instructions, tools):
        self.name = name
        self.instructions = instructions
        self.tools = tools

    def handle(self, user_input: str, context: UserContext):
        print(f"[Agent: {self.name}] {self.instructions}")

        # Filter tools based on context
        enabled_tools = [tool for tool in self.tools if tool.is_enabled(context.dict())]

        if not enabled_tools:
            print("⚠️ No tools available to handle this request.")
            return

        for tool in enabled_tools:
            result = tool.invoke(context)
            result = output_guardrail(result)
            print(f"> {result}")

# Agents with tools
billing_agent = Agent(
    "BillingAgent",
    "Handling billing issues (e.g., refunds).",
    tools=[refund_tool]
)

tech_support_agent = Agent(
    "TechSupportAgent",
    "Handling technical issues (e.g., service restart).",
    tools=[restart_tool]
)

general_support_agent = Agent(
    "GeneralSupportAgent",
    "Handling general inquiries and FAQs.",
    tools=[faq_tool]
)

# ---------- Triage Agent ----------
def triage(user_input: str, context: UserContext) -> Agent:
    input_lower = user_input.lower()

    if "refund" in input_lower or "billing" in input_lower:
        context.issue_type = "billing"
        return billing_agent
    elif "restart" in input_lower or "error" in input_lower or "technical" in input_lower:
        context.issue_type = "technical"
        return tech_support_agent
    else:
        context.issue_type = "general"
        return general_support_agent

# ---------- Optional Output Guardrail ----------
def output_guardrail(text):
    forbidden = ["sorry", "apologize", "regret"]
    if any(word in text.lower() for word in forbidden):
        return "[Filtered Output: Apology statements removed]"
    return text

# ---------- CLI Loop ----------
def run_support_system():
    print("👋 Welcome to the Console Support Agent System!")
    name = input("Enter your name: ").strip()
    premium_input = input("Are you a premium user? (yes/no): ").strip().lower()
    is_premium_user = premium_input in ["yes", "y"]

    context = UserContext(name=name, is_premium_user=is_premium_user)

    while True:
        print("\nHow can I help you today? (type 'exit' to quit)")
        user_input = input("> ").strip()
        if user_input.lower() == "exit":
            print("👋 Goodbye!")
            sys.exit(0)

        agent = triage(user_input, context)
        print(f"[System] Routing to: {agent.name}...\n")
        agent.handle(user_input, context)

# ---------- Run the App ----------
if __name__ == "__main__":
    run_support_system()
