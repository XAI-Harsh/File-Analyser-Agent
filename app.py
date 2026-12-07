
import streamlit as st

st.set_page_config(
    page_title="File Analyser Agent",
    page_icon="📄"
)

st.title("📄 File Analyser Agent")

st.write("Upload a TXT or PDF document and ask questions about it.")

uploaded_file = st.file_uploader(
    "Upload your document",
    type=["txt", "pdf"]
)

if uploaded_file is not None:

    if st.button("Process Document"):

        with st.spinner("Processing document..."):

            from rag_pipeline_v2 import create_rag_pipeline
            from agent import create_document_agent

            file_path = f"documents/{uploaded_file.name}"

            with open(file_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

            collection = create_rag_pipeline(file_path)

            agent = create_document_agent(collection)

            st.session_state.agent = agent

            st.success("Document processed successfully!")

# Question-answering section
if "agent" in st.session_state:

    st.subheader("Ask questions about your document")

    question = st.chat_input("Enter your question...")

    if question:
    
        with st.spinner("Analysing your document..."):

            result = st.session_state.agent.invoke({
                "messages": [
                    {"role": "user", "content": question}
                ]
            })

            answer = result["messages"][-1].content

        st.chat_message("user").write(question)

        st.chat_message("assistant").write(answer)
