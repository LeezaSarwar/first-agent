📝 Assignment Description
Assignment Title: Console-Based Support Agent System using OpenAI Agents SDK
Submitted By: Leeza Sarwar
Course/Subject: AI Agents / OpenAI SDK Applications

🎯 Objective of the Project
The goal of this project was to design and implement a console-based multi-agent support system using the OpenAI Agents SDK principles, that can handle various types of user queries, such as:

Billing-related issues

Technical support

General FAQs

This project simulates how real-world customer service agents work in coordination, using triage, specialization, and context sharing.

🧠 System Architecture
This system includes:

One triage agent: Decides where to route the user's query.

Three specialized agents:

BillingAgent

TechSupportAgent

GeneralSupportAgent

Context sharing using a UserContext model (via Pydantic) to retain information such as:

User name

Premium membership status

Type of issue

HOW TO RUN 
  how to run : first install python second install uv  
  how to run agent : uv run main.py


FINAL OUTPUT: 

👋 Welcome to the Console Support Agent System!
Enter your name: Leeza
Are you a premium user? (yes/no): yes

How can I help you today? (type 'exit' to quit)
> I want a refund

[System] Routing to: BillingAgent...

[Agent: BillingAgent] Billing support (refunds, invoices)
[Tool Execution] Running `refund()`...
> ✅ Refund initiated for user Leeza.


🙋‍♀️ FINAL WORDS
This console-based support system was developed by Leeza Sarwar as part of an academic assignment to showcase the real-world application of multi-agent systems and tool-based AI architectures using context-aware logic.

