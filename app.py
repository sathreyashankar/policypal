import requests
import streamlit as st

from rag import NOT_FOUND, ask

st.title("PolicyPal")
question = st.text_input("Ask about company documents")

if question:
    try:
        with st.spinner("retreiveing..."):
            answer, found = ask(question)
    except FileNotFoundError:
        st.error("Run this first: python prepare.py")
    except requests.RequestException as error:
        st.error(f"Is Ollama open? ({error})")
    else:
        st.write(answer)
        if NOT_FOUND not in answer:
            st.subheader("Where I looked")
            for piece in found:
                with st.expander(f"{piece['file']}, page {piece['page']}"):
                    st.write(piece["text"])