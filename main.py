from langchain_ollama import ChatOllama

from langchain.agents import (
    create_tool_calling_agent,
    AgentExecutor
)

from tools import (
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information_tool
)

from prompt_template import prompt


# LLM

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


# Tool List

tools = [
    attendance_calculator,
    result_calculator,
    fee_balance_calculator,
    library_fine_calculator,
    hostel_fee_calculator,
    student_information_tool
]

# Agent

agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)


# Executor

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)


print("=" * 60)
print("COLLEGE ASSISTANT")
print("=" * 60)

while True:

    user_input = input(
        "\nStudent: "
    )

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = (
        agent_executor.invoke(
            {
                "input": user_input
            }
        )
    )

    print(
        "\nAssistant:",
        response["output"]
    )

