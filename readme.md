Financial Self-RAG Q&A System
=============================

A robust, local RAG (Retrieval-Augmented Generation) application designed for financial analysts. This project implements a **Self-RAG** logic to eliminate hallucinations by cross-referencing every numerical figure in an AI-generated answer against the original source document (PDF) before displaying it to the user.

Description
-----------

In financial reporting, accuracy is non-negotiable. Traditional RAG systems often suffer from "hallucinated" numbers—where an LLM might confidently state a revenue figure that isn't in the source text.

This project solves this by:

1.  **Structuring Data:** Converting raw JSON financial records into clean, table-heavy PDFs.
    
2.  **Verified Retrieval:** Using a vector database (ChromaDB) to fetch specific company data.
    
3.  **Numerical Guardrails:** Running a "Self-Check" verification loop that uses regex to ensure every dollar amount, percentage, and growth figure in the LLM's response exists verbatim in the retrieved context.
    

Features
--------

*   **JSON-to-PDF Pipeline:** Automatically generates professional financial reports for multiple companies.
    
*   **Self-Verification Loop:** Detects and flags hallucinations in real-time.
    
*   **Local-First Architecture:** Runs entirely on your machine using Ollama (Llama 3.2) for privacy and security.
    
*   **Interactive UI:** A Streamlit dashboard for querying reports and viewing audit trails.
    
*   **Multi-Company Support:** Handles a portfolio of different corporate earnings reports within a single vector store.
    

Tech Stack
----------

*   **Language:** Python 3.13
    
*   **LLM Engine:** [Ollama](https://ollama.com/) (Model: llama3.2)
    
*   **Embeddings:** nomic-embed-text
    
*   **Backend:** FastAPI
    
*   **Frontend:** Streamlit
    
*   **Vector Database:** ChromaDB
    
*   **Framework:** LangChain
    
*   **PDF Generation:** fpdf2
    

Installation
------------

### Prerequisites

*   Python 3.13+ installed.
    
*   Ollama installed and running.
    

### Steps

1.  Bashgit clone https://github.com/your-username/self-rag-financial-qa.gitcd self-rag-financial-qa
    
2.  Bashpython -m venv myenvsource myenv/bin/activate # On Windows: myenv\\Scripts\\activate
    
3.  Bashpip install -r requirements.txt
    
4.  Bashollama pull llama3.2ollama pull nomic-embed-text
    

Usage
-----

### 1\. Generate the Source PDF

Run the script to convert your report.json into the source document for the RAG:

Bash

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   python jsontoPdf.py   `

### 2\. Start the Backend API

This initializes the vector store and starts the FastAPI server:

Bash

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   python app.py   `

### 3\. Launch the UI

In a new terminal window (with myenv active), run:

Bash

Plain textANTLR4BashCC#CSSCoffeeScriptCMakeDartDjangoDockerEJSErlangGitGoGraphQLGroovyHTMLJavaJavaScriptJSONJSXKotlinLaTeXLessLuaMakefileMarkdownMATLABMarkupObjective-CPerlPHPPowerShell.propertiesProtocol BuffersPythonRRubySass (Sass)Sass (Scss)SchemeSQLShellSwiftSVGTSXTypeScriptWebAssemblyYAMLXML`   streamlit run ui.py   `

How the Self-RAG Logic Works
----------------------------

The core of the "Self-Check" resides in the verify\_numbers function. When a user asks a question:

1.  **Retrieve:** ChromaDB pulls the top $k$ chunks relevant to the query.
    
2.  **Generate:** The LLM produces an answer based on those chunks.
    
3.  **Validate:** The system extracts every number (e.g., $4.2B, 12%, 850M) from the LLM response and checks if that string exists within the retrieved chunks.
    
4.  **Action:** \* If **Valid**: The answer is shown with a green checkmark.
    
    *   If **Invalid**: A warning is triggered, alerting the user to a potential hallucination and showing the raw context for manual auditing.
        

Screenshots/Demo
----------------

_(Placeholder for an image showing the Streamlit UI with a "Hallucination Detected" warning vs a "Verified Answer" success message)_

Contributing
------------

Contributions are welcome! Please follow these steps:

1.  Fork the project.
    
2.  Create your Feature Branch (git checkout -b feature/AmazingFeature).
    
3.  Commit your changes (git commit -m 'Add some AmazingFeature').
    
4.  Push to the branch (git push origin feature/AmazingFeature).
    
5.  Open a Pull Request.
    

License
-------

Distributed under the [MIT License](https://spdx.org/licenses/MIT.html).

Contact
-------

Vignesh Nagarajan - AI Developer

Project Link: [https://github.com/your-username/self-rag-financial-qa](https://www.google.com/search?q=https://github.com/your-username/self-rag-financial-qa)

Acknowledgments
---------------

*   The Ollama team for providing an incredible local LLM runtime.
    
*   LangChain for the RAG orchestration components.
    
*   The South Indian Superstar Thalapathy Vijay for the inspiration.