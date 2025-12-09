import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import base64
import os


def encode_image(image_file):
        return base64.b64encode(image_file.read()).decode()


# Load a local vision model from Ollama (no API key needed)
llm = ChatOllama(model="llava")     # or "llama3.2-vision", or "moondream"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that can describe images."),
        (
            "human",
            [
                {"type": "text", "text": "{input}"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,""{image}",
                        "detail": "low",
                    },
                },
            ],
        ),
    ]
)

chain = prompt | llm
st.title("Image Analyzer")
uploaded_file=st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
question=st.text_input("Ask a question about the image:")
if question:
    image=encode_image(uploaded_file)
    response = chain.invoke({"input": question,"image": image})
    st.write(response.content)