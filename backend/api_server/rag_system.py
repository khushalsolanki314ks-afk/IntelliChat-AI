"""
CapitalAI - RAG (Retrieval Augmented Generation) System
Simplified version that works with available libraries
"""

import os
import re
from typing import List, Dict, Optional, Tuple
from finance_knowledge_base import FINANCE_KNOWLEDGE_BASE
import logging

logger = logging.getLogger(__name__)

class SimpleRAG:
    """
    Simple but effective RAG system that works without heavy dependencies
    Falls back gracefully if embeddings unavailable
    """
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        """Initialize Simple RAG system"""
        self.persist_directory = persist_directory
        self.documents: List[Tuple[str, str]] = []  # (content, source)
        self.embeddings_available = False
        self._prepare_knowledge_base()
        
    def _prepare_knowledge_base(self):
        """Extract and organize knowledge base documents"""
        logger.info("📚 Preparing finance knowledge base...")
        
        def extract_sections(obj, path=""):
            """Recursively extract sections from knowledge base"""
            if isinstance(obj, dict):
                for key, value in obj.items():
                    new_path = f"{path}/{key}" if path else key
                    extract_sections(value, new_path)
            elif isinstance(obj, str) and len(obj) > 50:
                # Store document with source path
                self.documents.append((obj, path))
        
        try:
            extract_sections(FINANCE_KNOWLEDGE_BASE)
            logger.info(f"✅ Loaded {len(self.documents)} knowledge documents")
        except Exception as e:
            logger.error(f"❌ Failed to load knowledge base: {e}")
    
    def _keyword_search(self, query: str, k: int = 3) -> List[Tuple[str, str, float]]:
        """
        Simple keyword-based search
        Returns: List of (content, source, relevance_score)
        """
        query_lower = query.lower()
        query_words = set(re.findall(r'\b\w+\b', query_lower))
        
        results = []
        for doc, source in self.documents:
            doc_lower = doc.lower()
            doc_words = set(re.findall(r'\b\w+\b', doc_lower))
            
            # Calculate relevance as word overlap
            common_words = query_words & doc_words
            if common_words:
                relevance = len(common_words) / len(query_words)
                results.append((doc, source, relevance))
        
        # Sort by relevance score
        results.sort(key=lambda x: x[2], reverse=True)
        return results[:k]
    
    def _try_semantic_search(self, query: str, k: int = 3) -> Optional[List[Tuple[str, str, float]]]:
        """
        Try to use embeddings if available
        Falls back to keyword search if not
        """
        try:
            from sentence_transformers import SentenceTransformer
            import numpy as np
            
            # Load model
            model = SentenceTransformer('all-MiniLM-L6-v2')
            
            # Encode query and documents
            query_embedding = model.encode(query)
            doc_embeddings = [model.encode(doc[0][:500]) for doc in self.documents]  # Limit doc size
            
            # Calculate similarities
            from sklearn.metrics.pairwise import cosine_similarity
            similarities = cosine_similarity([query_embedding], doc_embeddings)[0]
            
            # Get top k
            top_indices = np.argsort(similarities)[-k:][::-1]
            results = [
                (self.documents[i][0], self.documents[i][1], float(similarities[i]))
                for i in top_indices if similarities[i] > 0
            ]
            
            self.embeddings_available = True
            logger.info("✅ Using semantic search with embeddings")
            return results
            
        except Exception as e:
            logger.debug(f"Semantic search unavailable: {e}")
            return None
    
    def retrieve(self, query: str, k: int = 3) -> List[str]:
        """
        Retrieve relevant documents
        Tries semantic search first, falls back to keyword search
        """
        # Try semantic search first
        results = self._try_semantic_search(query, k)
        
        # Fall back to keyword search
        if not results:
            results = self._keyword_search(query, k)
        
        # Extract just the content
        return [result[0] for result in results]
    
    def query(self, question: str) -> Dict:
        """
        Answer a question using retrieved knowledge
        Returns dict with answer and sources
        """
        try:
            # Retrieve relevant documents
            retrieved_docs = self.retrieve(question, k=3)
            
            if not retrieved_docs:
                return {
                    "answer": "I couldn't find relevant information to answer your question.",
                    "sources": []
                }
            
            # Combine retrieved context
            context = "\n\n".join(retrieved_docs[:2])  # Use top 2 most relevant
            
            # Try to use LLM if available
            answer = self._generate_answer(question, context)
            
            return {
                "answer": answer,
                "sources": [doc[:200] + "..." for doc in retrieved_docs[:2]],
                "retrieval_method": "semantic" if self.embeddings_available else "keyword"
            }
            
        except Exception as e:
            logger.error(f"❌ Query failed: {e}")
            return {
                "answer": f"Error processing query: {str(e)}",
                "sources": []
            }
    
    def _generate_answer(self, question: str, context: str) -> str:
        """Generate answer using LLM if available"""
        try:
            # Try deprecated google-generativeai package (fallback)
            try:
                import google.generativeai as genai
                model = genai.GenerativeModel('gemini-pro')
                
                prompt = f"""You are CapitalAI, an expert financial advisor. Answer the user's question 
using the provided financial knowledge context. Be specific and cite numbers when relevant.

Knowledge Context:
{context[:1000]}

User Question: {question}

Provide a clear, helpful answer:"""
                
                response = model.generate_content(prompt)
                if response and response.text:
                    return response.text
            except:
                pass
            
            # If no LLM available, create template response
            return f"""Based on the financial knowledge provided:

{context[:500]}...

This information should help answer your question about {question[:50]}."""
            
        except Exception as e:
            logger.debug(f"LLM generation failed: {e}")
            return f"Retrieved financial information:\n\n{context[:300]}..."


# Global instance
_rag_instance = None

def get_rag_system() -> SimpleRAG:
    """Get or create RAG system instance"""
    global _rag_instance
    if _rag_instance is None:
        _rag_instance = SimpleRAG()
        logger.info("✅ SimpleRAG system initialized")
    return _rag_instance

def query_knowledge(question: str) -> Dict:
    """Query the knowledge base"""
    rag = get_rag_system()
    return rag.query(question)

