# File Analyser Agent

An AI-powered application that allows users to upload TXT and PDF documents and ask questions about their content.

## Features
- Upload TXT and PDF files.
- Analyse document content.
- Ask questions in natural language.
- Get answers based on document information.
- Retrieve file metadata such as name, type, and size.

## Technologies Used
- Python
- LangChain
- Groq (GPT-OSS-20B)
- ChromaDB
- Sentence Transformers
- Streamlit

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/File-Analyser-Agent.git
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Add your Groq API key to a `.env` file:
   ```env
   GROQ_API_KEY=your_api_key
   ```

4. Run the application:
   ```bash
   streamlit run app.py
   ```