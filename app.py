
import streamlit as stream

stream.set_page_config(
    page_title="File Analyser Agent",
    page_icon="📄"
)

stream.title("📄 File Analyser Agent")

stream.write("Upload a TXT or PDF document and ask questions about it.")

uploaded_file = stream.file_uploader(
    "Upload your document",
    type=["txt", "pdf"]
)

if uploaded_file is not None:

    if stream.button("Process Document"):

        with stream.spinner("Processing document..."):

            from rag_pipeline_v2 import create_rag_pipeline
            from agent import create_document_agent

            file_path = f"documents/{uploaded_file.name}"

            with open(file_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

            collection = create_rag_pipeline(file_path)

            agent = create_document_agent(collection, file_path)
        ## it preserves the values across reruns
            stream.session_state.agent = agent

            stream.success("Document processed successfully!")

# Question-answering section
if "agent" in stream.session_state:

    stream.subheader("Ask questions about your document")

    question = stream.chat_input("Enter your question...")

    if question:
    
        with stream.spinner("Analysing your document..."):
        #agent execution-------------------------------------
            result = stream.session_state.agent.invoke({
                "messages": [
                    {"role": "user", "content": question}
                ]
            })

            answer = result["messages"][-1].content

        stream.chat_message("user").write(question)

        stream.chat_message("assistant").write(answer)
