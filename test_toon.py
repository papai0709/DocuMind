#!/usr/bin/env python3
"""
Quick test to verify TOON compression is working
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.toon import TOON

def test_compression():
    toon = TOON()
    
    # Test cases
    test_texts = [
        "what is the assasse no",
        "what is the Assessee Id?",
        "The document contains information about the assessment and the assessee details.",
        "This is a test with many common words that should be compressed for better results."
    ]
    
    print("=" * 80)
    print("TOON COMPRESSION TEST")
    print("=" * 80)
    
    for i, text in enumerate(test_texts, 1):
        original_tokens = toon.count_tokens(text)
        compressed = toon.compress_content(text, aggressive=False)
        compressed_tokens = toon.count_tokens(compressed)
        savings = original_tokens - compressed_tokens
        percentage = (savings / original_tokens * 100) if original_tokens > 0 else 0
        
        print(f"\nTest {i}:")
        print(f"  Original:   '{text}'")
        print(f"  Compressed: '{compressed}'")
        print(f"  Tokens: {original_tokens} → {compressed_tokens} (saved {savings}, {percentage:.1f}%)")
    
    print("\n" + "=" * 80)
    print("Testing with aggressive compression:")
    print("=" * 80)
    
    long_text = """The document contains information about the assessment and the assessee details.
    This is important information that should be compressed. The system will process
    the data and provide the answer to your question about the document."""
    
    original_tokens = toon.count_tokens(long_text)
    compressed = toon.compress_content(long_text, aggressive=True)
    compressed_tokens = toon.count_tokens(compressed)
    savings = original_tokens - compressed_tokens
    percentage = (savings / original_tokens * 100) if original_tokens > 0 else 0
    
    print(f"\nOriginal ({original_tokens} tokens):")
    print(f"  {long_text}")
    print(f"\nCompressed ({compressed_tokens} tokens, saved {savings}, {percentage:.1f}%):")
    print(f"  {compressed}")

if __name__ == "__main__":
    test_compression()
