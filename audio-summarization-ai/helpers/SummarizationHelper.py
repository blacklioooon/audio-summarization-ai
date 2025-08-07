# helpers/SummarizationHelper.py
from langchain.chains.summarize import load_summarize_chain
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.llms import Ollama
from langchain.schema import Document

class SummarizationHelper:
    def __init__(self, model_name="phi3:latest"):
        self.llm = Ollama(model=model_name)
        self.chain = load_summarize_chain(
            self.llm,
            chain_type="map_reduce"
        )

    def split_text(self, text):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        return splitter.split_text(text)

    def splits_to_docs(self, splits):
        return [Document(page_content=chunk) for chunk in splits]

    def summarize(self, transcript):
        chunks = self.split_text(transcript)
        docs = self.splits_to_docs(chunks)
        return self.chain.run({"input_documents": docs})
