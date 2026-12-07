from rag_pipeline_v2 import create_rag_pipeline
from agent import create_document_agent

file_path = "documents/employee_policy.txt"

# Prepare the document
collection = create_rag_pipeline(file_path)

# Create the Agent
agent = create_document_agent(collection)

print("\nDocument Analyser Agent is ready!")

while True:

    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        break

    # Send question to Agent
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    # Display Agent's response
    print("\nAgent Response:")
    print(result["messages"][-1].content)