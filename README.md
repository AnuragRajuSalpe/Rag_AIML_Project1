# C++ Q&A Assistant --- Gemma 3, LangChain & Streamlit

A local AI chatbot project that explores how to build a
question-answering experience with **Gemma 3**, **Ollama**,
**LangChain**, and **Streamlit**. The repository also includes a Jupyter
Notebook that prepares C++ reference content for semantic search using
Hugging Face embeddings and FAISS.

The project is designed as a practical learning project: it brings
together a local language model, document loading, text chunking, vector
search, and Streamlit interface components.

## Overview

There are currently two related workflows in the repository:

1.  **Streamlit + Gemma 3 chatbot** --- `app.py` runs a simple
    chat-style question interface. It sends the user's question to the
    locally running Gemma 3 model through Ollama and displays the
    generated response.
2.  **C++ document retrieval notebook** --- `CppQandA.ipynb` loads
    `CppData.txt`, splits the content into smaller chunks, creates
    embeddings with `all-MiniLM-L6-v2`, stores them in a FAISS vector
    store, and retrieves relevant chunks for a question.

The notebook currently demonstrates **semantic retrieval**: it finds
relevant C++ text passages. The Streamlit chatbot currently sends
questions directly to Gemma 3. These two workflows are separate in the
uploaded code; the notebook's FAISS retriever is not yet connected to
`app.py`. Connecting retrieval to the Gemma 3 prompt would make this a
complete retrieval-augmented generation (RAG) chatbot.

## Features

-   Ask questions through a simple Streamlit interface.
-   Generate concise responses using the local Gemma 3 model with
    Ollama.
-   Load C++ reference material from a text file.
-   Split long documents into smaller overlapping chunks.
-   Generate semantic embeddings with Hugging Face sentence-transformer
    models.
-   Build a FAISS vector store and retrieve relevant C++ content.
-   Explore Streamlit widgets, including text inputs, buttons, radio
    buttons, select boxes, sliders, forms, and CSV uploads.

## Technology Stack

  -----------------------------------------------------------------------
  Technology                          Purpose
  ----------------------------------- -----------------------------------
  Python                              Main programming language

  Streamlit                           Web interface and interactive
                                      widgets

  Ollama                              Runs the language model locally

  Gemma 3                             Generates chatbot responses

  LangChain                           Prompt templates, model
                                      integration, document processing

  Hugging Face Embeddings             Converts text chunks into vector
                                      representations

  FAISS                               Stores and searches document
                                      vectors

  Jupyter Notebook                    Experiments with the document
                                      retrieval pipeline

  Pandas                              Reads uploaded CSV files in the
                                      Streamlit examples
  -----------------------------------------------------------------------

## Repository Structure

``` text
project/
│
├── app.py                  # Streamlit chatbot powered by Ollama + Gemma 3
├── CppQandA.ipynb          # Notebook for C++ document loading and semantic search
├── CppData.txt             # C++ reference and interview Q&A content
├── streamlitControls.py    # Streamlit widget and CSV-upload examples
├── streamlit_tutorials.py  # Streamlit widget and conditional-logic examples
├── requirements.txt        # Python dependencies
└── README.md
```

## Getting Started

### 1. Prerequisites

Install the following before running the project:

-   Python 3.10 or later
-   Git
-   Ollama
-   Jupyter Notebook or JupyterLab (for the notebook workflow)

### 2. Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_REPOSITORY_FOLDER>
```

Replace the placeholders with your repository URL and folder name.

### 3. Create and activate a virtual environment

**Windows --- PowerShell**

``` powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

**Windows --- Command Prompt**

``` cmd
python -m venv myenv
myenv\Scripts\activate
```

**macOS / Linux**

``` bash
python3 -m venv myenv
source myenv/bin/activate
```

### 4. Install dependencies

Make sure `requirements.txt` is in the project root, then run:

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Install and start Gemma 3 with Ollama

Install Ollama from [ollama.com](https://ollama.com), then download the
Gemma 3 model:

``` bash
ollama pull gemma3
```

Start the local Ollama service if it is not already running:

``` bash
ollama serve
```

Keep the Ollama service running while using the chatbot. The model runs
locally through Ollama; the application does not require a hosted model
API key.

## Run the Streamlit Gemma 3 Chatbot

From the project root, with the virtual environment activated and Ollama
running:

``` bash
streamlit run app.py
```

Streamlit will print a local URL in the terminal, usually:

``` text
http://localhost:8501
```

Open that address in your browser, enter a question, and the application
will send it to Gemma 3 through Ollama.

## Run the C++ Q&A Retrieval Notebook

The notebook workflow uses `CppData.txt` as its source document. Keep
`CppData.txt` in the same working directory as `CppQandA.ipynb`.

1.  Start Jupyter:

    ``` bash
    jupyter notebook
    ```

2.  Open `CppQandA.ipynb`.

3.  Run the cells from top to bottom.

The notebook performs these steps:

1.  Loads `CppData.txt` with LangChain's `TextLoader`.
2.  Splits the document using `RecursiveCharacterTextSplitter` with a
    chunk size of 200 characters and an overlap of 20 characters.
3.  Creates embeddings using the `all-MiniLM-L6-v2` model through
    `HuggingFaceEmbeddings`.
4.  Builds a FAISS vector store from the document chunks.
5.  Accepts a C++ question and uses similarity search to retrieve
    relevant passages.

**Important:** The notebook currently prints the retrieved passages. It
does not yet pass those passages to Gemma 3 to generate a grounded
answer, and it does not currently expose the FAISS search through the
Streamlit app.

## Run the Streamlit Learning Examples

The repository also contains standalone examples for learning Streamlit
widgets.

Run the controls example:

``` bash
streamlit run streamlitControls.py
```

Run the tutorial example:

``` bash
streamlit run streamlit_tutorials.py
```

These examples demonstrate interactive controls such as buttons, text
inputs, radio buttons, select boxes, sliders, forms, conditional
messages, and CSV file uploads.

## Dependencies

The `requirements.txt` file contains the project's Python packages:

``` text
# Streamlit interface
streamlit
pandas
# LangChain core and integrations
langchain
langchain_community
langchain-ollama
langchain_text_splitters
langchain_huggingface
# Embeddings and vector database
sentence_transformers
faiss-cpu

```

Ollama itself is installed separately as a system application; it is not
installed through `pip`.

## Troubleshooting

  ------------------------------------------------------------------------
  Issue                               What to check
  ----------------------------------- ------------------------------------
  `ollama` command is not recognized  Install Ollama and reopen the
                                      terminal.

  Gemma 3 model is unavailable        Run `ollama pull gemma3` and verify
                                      the model with `ollama list`.

  Streamlit cannot connect to Ollama  Make sure the Ollama service is
                                      running, then rerun
                                      `streamlit run app.py`.

  `ModuleNotFoundError`               Activate the virtual environment and
                                      run
                                      `pip install -r requirements.txt`.

  `CppData.txt` is not found in       Keep the text file in the notebook's
  Jupyter                             working directory or update the
                                      loader path.

  First embedding run takes time      The Hugging Face embedding model may
                                      need to download the first time it
                                      is used.
  ------------------------------------------------------------------------

## Current Scope and Future Improvements

The current repository demonstrates the chatbot and document-retrieval
building blocks separately. Possible next improvements include:

-   Connect the FAISS retriever to the Gemma 3 LangChain prompt.
-   Build a single Streamlit C++ Q&A interface that retrieves relevant
    document chunks before generating an answer.
-   Display source passages alongside the generated answer.
-   Add chat history and a clear-chat option.
-   Add document upload support so users can ask questions about their
    own files.
-   Add validation and clearer error handling for missing models or
    source documents.

## Learning Outcomes

By exploring this project, you can practice:

-   Building local LLM applications with Ollama and Gemma 3.
-   Creating prompt templates and LangChain model pipelines.
-   Loading and splitting text documents.
-   Generating sentence embeddings.
-   Performing semantic similarity search with FAISS.
-   Creating interactive Python applications with Streamlit.

## Acknowledgements

Built for learning and experimentation with open-source tools and local
AI workflows.
