"""
PDF reading and analysis system for tender documents
"""
import os
from typing import Dict, Optional
from pathlib import Path
from urllib.parse import urljoin, urlsplit

try:
    import requests
except ImportError:
    requests = None

# Documents are only downloaded from the portal the tenders come from. Accepting any
# URL would let a user make the server call internal addresses (SSRF).
ALLOWED_HOSTS = ("pncp.gov.br",)
MAX_PDF_BYTES = 25 * 1024 * 1024
MAX_REDIRECTS = 3


def is_allowed_url(url: str) -> bool:
    """True only for https URLs on an allowed host or one of its subdomains"""
    try:
        parts = urlsplit(url)
        port = parts.port
    except ValueError:
        return False
    host = (parts.hostname or "").lower()
    return (
        parts.scheme == "https"
        and port in (None, 443)
        and parts.username is None
        and any(host == h or host.endswith("." + h) for h in ALLOWED_HOSTS)
    )


class PDFReader:
    """Reads and extracts information from tender PDF documents"""
    
    def __init__(self, upload_dir: str = "uploads/documents"):
        self.upload_dir = Path(upload_dir)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
    
    async def download_pdf(self, url: str, tender_id: int) -> Optional[str]:
        """
        Downloads PDF from tender URL
        
        Returns:
            Path to downloaded file or None
        """
        if requests is None:
            print("⚠️ Module 'requests' not installed. Run: pip install requests")
            return None
        
        try:
            content = self._fetch(url)
            if content is None:
                return None
            
            # Save the file
            filename = f"tender_{tender_id}.pdf"
            file_path = self.upload_dir / filename
            
            with open(file_path, 'wb') as f:
                f.write(content)
            
            return str(file_path)
        except Exception as e:
            print(f"Error downloading PDF: {e}")
            return None
    
    def _fetch(self, url: str) -> Optional[bytes]:
        """Downloads a PDF, checking every redirect against the allowed hosts"""
        for _ in range(MAX_REDIRECTS + 1):
            if not is_allowed_url(url):
                print("Download refused: URL is not on an allowed host")
                return None
            
            with requests.get(url, timeout=30, stream=True, allow_redirects=False) as response:
                if response.is_redirect:
                    url = urljoin(url, response.headers["Location"])
                    continue
                
                response.raise_for_status()
                content = bytearray()
                for chunk in response.iter_content(64 * 1024):
                    content.extend(chunk)
                    if len(content) > MAX_PDF_BYTES:
                        print("Download refused: file is too large")
                        return None
                
                if not content.startswith(b"%PDF-"):
                    print("Download refused: file is not a PDF")
                    return None
                return bytes(content)
        
        print("Download refused: too many redirects")
        return None
    
    def extract_text(self, pdf_path: str) -> Optional[str]:
        """
        Extracts text from PDF
        
        TODO: Implement with PyPDF2 or pdfplumber
        """
        try:
            # Currently returns placeholder
            # TODO: import PyPDF2 or pdfplumber
            # with open(pdf_path, 'rb') as f:
            #     reader = PyPDF2.PdfReader(f)
            #     text = ""
            #     for page in reader.pages:
            #         text += page.extract_text()
            #     return text
            return "Extracted PDF text (implement PyPDF2/pdfplumber)"
        except Exception as e:
            print(f"Error extracting text: {e}")
            return None
    
    def extract_requirements(self, text: str) -> Dict:
        """
        Extracts requirements from tender using AI
        
        TODO: Integrate with OpenAI/Claude for intelligent analysis
        """
        # Currently returns basic structure
        return {
            "required_documents": [],
            "delivery_deadline": None,
            "max_value": None,
            "technical_specifications": [],
            "payment_conditions": None,
            "guarantees": None
        }
    
    def generate_summary(self, text: str) -> str:
        """
        Generates tender summary using AI
        
        TODO: Integrate with AI for intelligent summarization
        """
        # Currently returns placeholder
        return f"""
TENDER SUMMARY

[AI-generated summary - implement OpenAI/Claude integration]

Analyzed text: {len(text)} characters
"""
    
    def analyze_critical_points(self, text: str) -> Dict:
        """
        Analyzes critical points of the tender
        
        TODO: Use AI to identify critical points
        """
        return {
            "critical_points": [],
            "special_requirements": [],
            "important_deadlines": [],
            "relevant_values": []
        }

