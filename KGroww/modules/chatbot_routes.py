from flask import Blueprint, render_template, request, jsonify, Response
import os

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    CSVLoader
)
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM


chatbot = Blueprint("chatbot", __name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


embedding = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

vectorstore = None


llm = OllamaLLM(
    model="gemma:2b",
    temperature=0.1,
    num_predict=200
)


@chatbot.route("/chatbot")
def chatbot_page():
    return render_template("chatbot.html")


@chatbot.route("/upload", methods=["POST"])
def upload():

    global vectorstore

    file = request.files.get("file")

    if not file:
        return jsonify({"message": "No file selected"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)

    file.save(filepath)

    if file.filename.endswith(".pdf"):
        loader = PyPDFLoader(filepath)

    elif file.filename.endswith(".docx"):
        loader = Docx2txtLoader(filepath)

    elif file.filename.endswith(".csv") or file.filename.endswith(".xlsx"):
        loader = CSVLoader(filepath)

    else:
        return jsonify({"message": "Unsupported file format"}), 400

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=20
    )

    chunks = splitter.split_documents(documents)

    vectorstore = Chroma.from_documents(
        chunks,
        embedding
    )

    return jsonify({
        "message": f"{file.filename} processed successfully!"
    })


@chatbot.route("/chat", methods=["POST"])
def chat():

    global vectorstore, llm

    if vectorstore is None:
        return Response(
            "Please upload a document first.",
            content_type="text/plain"
        )

    data = request.get_json()

    user_query = data.get("message", "")

    docs = vectorstore.similarity_search(
        user_query,
        k=4
    )

    context = "\n".join(
        doc.page_content for doc in docs
    )

    prompt = f"""
    You are analysing a financial report.
Answer using the context below.

Context:
{context}

Question:
{user_query}

Give a concise bullet point answer with emojis.
"""

    def generate():

        for chunk in llm.stream(prompt):
            yield chunk

    return Response(
        generate(),
        content_type="text/plain"
    )