import os
import tempfile
from typing import List, Optional
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import PyPDF2
import docx
from .config import CHUNK_SIZE, CHUNK_OVERLAP, SUPPORTED_FILE_TYPES, MAX_FILE_SIZE_MB


class DocumentProcessor:
    """Handles document loading, processing, and text extraction."""
    
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
        )
    
    def validate_file(self, uploaded_file) -> bool:
        """Validate uploaded file type and size."""
        if uploaded_file is None:
            return False
        
        # Check file extension
        file_extension = os.path.splitext(uploaded_file.name)[1].lower()
        if file_extension not in SUPPORTED_FILE_TYPES:
            st.error(f"Unsupported file type: {file_extension}. Supported types: {', '.join(SUPPORTED_FILE_TYPES)}")
            return False
        
        # Check file size
        if uploaded_file.size > MAX_FILE_SIZE_MB * 1024 * 1024:
            st.error(f"File size exceeds {MAX_FILE_SIZE_MB}MB limit.")
            return False
        
        return True
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file."""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text
        except Exception as e:
            st.error(f"Error reading PDF: {str(e)}")
            return ""
    
    def extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file."""
        try:
            doc = docx.Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            st.error(f"Error reading DOCX: {str(e)}")
            return ""
    
    def extract_text_from_txt(self, file_path: str) -> str:
        """Extract text from TXT file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            st.error(f"Error reading TXT: {str(e)}")
            return ""
    
    def process_uploaded_file(self, uploaded_file) -> Optional[List[Document]]:
        """Process an uploaded file and return document chunks."""
        if not self.validate_file(uploaded_file):
            return None
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tmp_file:
            tmp_file.write(uploaded_file.getbuffer())
            tmp_file_path = tmp_file.name
        
        try:
            # Extract text based on file type
            file_extension = os.path.splitext(uploaded_file.name)[1].lower()
            
            if file_extension == ".pdf":
                text = self.extract_text_from_pdf(tmp_file_path)
            elif file_extension == ".docx":
                text = self.extract_text_from_docx(tmp_file_path)
            elif file_extension == ".txt":
                text = self.extract_text_from_txt(tmp_file_path)
            else:
                st.error(f"Unsupported file type: {file_extension}")
                return None
            
            if not text.strip():
                st.error("No text content found in the file.")
                return None
            
            # Create document object
            document = Document(
                page_content=text,
                metadata={"source": uploaded_file.name, "file_type": file_extension}
            )
            
            # Split into chunks
            chunks = self.text_splitter.split_documents([document])
            
            return chunks
        
        except Exception as e:
            st.error(f"Error processing file {uploaded_file.name}: {str(e)}")
            return None
        
        finally:
            # Clean up temporary file
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
    
    def process_multiple_files(self, uploaded_files) -> List[Document]:
        """Process multiple uploaded files and return all document chunks."""
        all_chunks = []
        
        for uploaded_file in uploaded_files:
            with st.spinner(f"Processing {uploaded_file.name}..."):
                chunks = self.process_uploaded_file(uploaded_file)
                if chunks:
                    all_chunks.extend(chunks)
                    st.success(f"✅ Processed {uploaded_file.name} ({len(chunks)} chunks)")
                else:
                    st.error(f"❌ Failed to process {uploaded_file.name}")
        
        return all_chunks
