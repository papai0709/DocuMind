"""
Token Oriented Object Notation (TOON)
A specialized encoding system for reducing token usage in LLM interactions.
"""

import json
import re
from typing import Any, Dict, List, Union
import tiktoken


class TOON:
    """Token Oriented Object Notation - Optimizes data for minimal token usage."""
    
    # Abbreviation mappings for common keys
    KEY_ABBREV = {
        'content': 'c',
        'metadata': 'm',
        'source': 's',
        'page': 'p',
        'chunk_id': 'i',
        'timestamp': 't',
        'document': 'd',
        'question': 'q',
        'answer': 'a',
        'context': 'x',
        'sources': 'r',
        'page_content': 'pc',
        'total_pages': 'tp',
        'file_type': 'ft',
        'file_size': 'fs',
        'embedding': 'e',
        'score': 'sc',
        'relevance': 'rl'
    }
    
    # Reverse mapping
    ABBREV_KEY = {v: k for k, v in KEY_ABBREV.items()}
    
    # Common words to abbreviate in content
    CONTENT_ABBREV = {
        ' the ': ' t ',
        ' and ': ' & ',
        ' that ': ' tt ',
        ' with ': ' w/ ',
        ' from ': ' fr ',
        ' this ': ' ts ',
        ' have ': ' hv ',
        ' will ': ' wl ',
        ' would ': ' wd ',
        ' should ': ' sd ',
        ' could ': ' cd ',
        'information': 'info',
        'document': 'doc',
        'question': 'Q',
        'answer': 'A',
        'therefore': 'thus',
        'however': 'but',
        'although': 'though'
    }
    
    # Reverse content mapping
    CONTENT_EXPAND = {v: k for k, v in CONTENT_ABBREV.items()}
    
    def __init__(self, encoding_name: str = "cl100k_base"):
        """Initialize TOON with tiktoken encoding."""
        try:
            self.encoding = tiktoken.get_encoding(encoding_name)
        except:
            self.encoding = tiktoken.encoding_for_model("gpt-3.5-turbo")
    
    def count_tokens(self, text: str) -> int:
        """Count tokens in text."""
        return len(self.encoding.encode(text))
    
    def compress_keys(self, data: Union[Dict, List, Any]) -> Union[Dict, List, Any]:
        """Compress dictionary keys using abbreviations."""
        if isinstance(data, dict):
            compressed = {}
            for key, value in data.items():
                # Use abbreviation if available, otherwise keep original
                new_key = self.KEY_ABBREV.get(key, key)
                compressed[new_key] = self.compress_keys(value)
            return compressed
        elif isinstance(data, list):
            return [self.compress_keys(item) for item in data]
        else:
            return data
    
    def decompress_keys(self, data: Union[Dict, List, Any]) -> Union[Dict, List, Any]:
        """Decompress abbreviated keys back to original."""
        if isinstance(data, dict):
            decompressed = {}
            for key, value in data.items():
                # Expand abbreviation if it exists, otherwise keep original
                original_key = self.ABBREV_KEY.get(key, key)
                decompressed[original_key] = self.decompress_keys(value)
            return decompressed
        elif isinstance(data, list):
            return [self.decompress_keys(item) for item in data]
        else:
            return data
    
    def compress_content(self, text: str, aggressive: bool = False) -> str:
        """
        Compress text content by abbreviating common words.
        
        Args:
            text: Text to compress
            aggressive: If True, apply more aggressive compression (may reduce readability)
        """
        compressed = text
        
        # Enhanced word replacements with case-insensitive matching
        word_replacements = {
            r'\bthe\b': 't',
            r'\band\b': '&',
            r'\bthat\b': 'tt',
            r'\bwith\b': 'w/',
            r'\bfrom\b': 'fr',
            r'\bthis\b': 'ts',
            r'\bhave\b': 'hv',
            r'\bwill\b': 'wl',
            r'\bwould\b': 'wd',
            r'\bshould\b': 'sd',
            r'\bcould\b': 'cd',
            r'\bwhat\b': 'wt',
            r'\bwhere\b': 'whr',
            r'\bwhen\b': 'whn',
            r'\bwhich\b': 'wch',
            r'\btheir\b': 'thr',
            r'\bthere\b': 'thr',
            r'\bthey\b': 'thy',
            r'\bwere\b': 'wr',
            r'\bbeen\b': 'bn',
            r'\bhas\b': 'hs',
            r'\bhad\b': 'hd',
            r'\bfor\b': '4',
            r'\bto\b': '2',
            r'\byou\b': 'u',
            r'\byour\b': 'ur',
            r'\bare\b': 'r',
            r'\binformation\b': 'info',
            r'\bdocument\b': 'doc',
            r'\bquestion\b': 'Q',
            r'\banswer\b': 'A',
            r'\btherefore\b': 'thus',
            r'\bhowever\b': 'but',
            r'\balthough\b': 'tho',
            r'\bbecause\b': 'bc',
            r'\bthrough\b': 'thru',
            r'\babout\b': 'abt',
            r'\bsome\b': 'sm',
            r'\bmany\b': 'mny',
            r'\bmore\b': 'mr',
            r'\bmost\b': 'mst',
            r'\bother\b': 'othr',
            r'\bsuch\b': 'sch',
            r'\bonly\b': 'onl',
            r'\bvery\b': 'vry',
        }
        
        # Apply word-boundary based replacements (case-insensitive)
        for pattern, replacement in word_replacements.items():
            compressed = re.sub(pattern, replacement, compressed, flags=re.IGNORECASE)
        
        if aggressive:
            # Remove extra whitespace
            compressed = re.sub(r'\s+', ' ', compressed)
            # Remove articles at start of sentences
            compressed = re.sub(r'([.!?]\s+)(The|A|An)\s+', r'\1', compressed, flags=re.IGNORECASE)
            # Remove redundant punctuation
            compressed = re.sub(r'([.,!?])\1+', r'\1', compressed)
            # Reduce multiple newlines
            compressed = re.sub(r'\n\s*\n+', '\n', compressed)
        
        return compressed.strip()
    
    def decompress_content(self, text: str) -> str:
        """Decompress abbreviated text back to full form."""
        decompressed = text
        
        # Reverse mappings for decompression (order matters - reverse of compression)
        reverse_replacements = {
            r'\bvry\b': 'very',
            r'\bonl\b': 'only',
            r'\bsch\b': 'such',
            r'\bothr\b': 'other',
            r'\bmst\b': 'most',
            r'\bmr\b': 'more',
            r'\bmny\b': 'many',
            r'\bsm\b': 'some',
            r'\babt\b': 'about',
            r'\bthru\b': 'through',
            r'\bbc\b': 'because',
            r'\btho\b': 'although',
            r'\bthus\b': 'therefore',
            r'\bA\b': 'answer',
            r'\bQ\b': 'question',
            r'\bdoc\b': 'document',
            r'\binfo\b': 'information',
            r'\bur\b': 'your',
            r'\bu\b': 'you',
            r'\b4\b': 'for',
            r'\b2\b': 'to',
            r'\br\b': 'are',
            r'\bhd\b': 'had',
            r'\bhs\b': 'has',
            r'\bbn\b': 'been',
            r'\bwr\b': 'were',
            r'\bthy\b': 'they',
            r'\bthr\b': 'there',  # Could be 'their' or 'there', using 'there' as default
            r'\bwch\b': 'which',
            r'\bwhn\b': 'when',
            r'\bwhr\b': 'where',
            r'\bwt\b': 'what',
            r'\bcd\b': 'could',
            r'\bsd\b': 'should',
            r'\bwd\b': 'would',
            r'\bwl\b': 'will',
            r'\bhv\b': 'have',
            r'\bts\b': 'this',
            r'\bfr\b': 'from',
            r'\bw/\b': 'with',
            r'\btt\b': 'that',
            r'\b&\b': 'and',
            r'\bt\b': 'the',
        }
        
        # Apply reverse replacements (case-insensitive)
        for pattern, replacement in reverse_replacements.items():
            decompressed = re.sub(pattern, replacement, decompressed, flags=re.IGNORECASE)
        
        return decompressed
    
    def encode(self, data: Union[Dict, List, Any], compress_text: bool = True, 
               aggressive: bool = False) -> str:
        """
        Encode data to TOON format (compressed JSON).
        
        Args:
            data: Data to encode
            compress_text: Whether to compress text content
            aggressive: Use aggressive compression
        """
        # First compress keys
        compressed_data = self.compress_keys(data)
        
        # If compress_text is enabled, compress string values
        if compress_text:
            compressed_data = self._compress_text_values(compressed_data, aggressive)
        
        # Convert to compact JSON
        return json.dumps(compressed_data, separators=(',', ':'), ensure_ascii=False)
    
    def decode(self, toon_string: str, decompress_text: bool = True) -> Union[Dict, List, Any]:
        """
        Decode TOON format back to original data.
        
        Args:
            toon_string: TOON encoded string
            decompress_text: Whether to decompress text content
        """
        # Parse JSON
        data = json.loads(toon_string)
        
        # Decompress keys
        decompressed_data = self.decompress_keys(data)
        
        # If decompress_text is enabled, decompress string values
        if decompress_text:
            decompressed_data = self._decompress_text_values(decompressed_data)
        
        return decompressed_data
    
    def _compress_text_values(self, data: Union[Dict, List, Any], aggressive: bool) -> Union[Dict, List, Any]:
        """Recursively compress text values in data structure."""
        if isinstance(data, dict):
            return {k: self._compress_text_values(v, aggressive) for k, v in data.items()}
        elif isinstance(data, list):
            return [self._compress_text_values(item, aggressive) for item in data]
        elif isinstance(data, str):
            return self.compress_content(data, aggressive)
        else:
            return data
    
    def _decompress_text_values(self, data: Union[Dict, List, Any]) -> Union[Dict, List, Any]:
        """Recursively decompress text values in data structure."""
        if isinstance(data, dict):
            return {k: self._decompress_text_values(v) for k, v in data.items()}
        elif isinstance(data, list):
            return [self._decompress_text_values(item) for item in data]
        elif isinstance(data, str):
            return self.decompress_content(data)
        else:
            return data
    
    def optimize_prompt(
        self,
        prompt: str,
        context: str,
        max_context_tokens: int = 1200,
        force_aggressive: bool = False
    ) -> Dict[str, Any]:
        """
        Optimize a prompt with context to fit within token limits.
        
        Args:
            prompt: The question/prompt
            context: Context documents
            max_context_tokens: Maximum tokens for context
        
        Returns:
            Dict with optimized prompt, context, and token counts
        """
        prompt_tokens = self.count_tokens(prompt)
        context_tokens = self.count_tokens(context)
        
        original_total = prompt_tokens + context_tokens
        
        # Start from original context and only keep compressed variants if they improve token count.
        optimized_context = context
        optimized_context_tokens = context_tokens

        if force_aggressive:
            compressed_context = self.compress_content(context, aggressive=True)
            compressed_tokens = self.count_tokens(compressed_context)
            if compressed_tokens <= optimized_context_tokens:
                optimized_context = compressed_context
                optimized_context_tokens = compressed_tokens
        else:
            compressed_context = self.compress_content(context, aggressive=False)
            compressed_tokens = self.count_tokens(compressed_context)
            if compressed_tokens < optimized_context_tokens:
                optimized_context = compressed_context
                optimized_context_tokens = compressed_tokens

        # If still above budget, try aggressive compression (unless already forced).
        if not force_aggressive and optimized_context_tokens > max_context_tokens:
            aggressive_context = self.compress_content(context, aggressive=True)
            aggressive_tokens = self.count_tokens(aggressive_context)
            if aggressive_tokens < optimized_context_tokens:
                optimized_context = aggressive_context
                optimized_context_tokens = aggressive_tokens

        # If still above budget, truncate the best candidate to fit.
        if optimized_context_tokens > max_context_tokens:
            chars_per_token = len(optimized_context) / max(optimized_context_tokens, 1)
            target_chars = int(max_context_tokens * chars_per_token * 0.95)  # 95% safety margin
            optimized_context = optimized_context[:target_chars] + "..."
            optimized_context_tokens = self.count_tokens(optimized_context)

        optimized_total = prompt_tokens + optimized_context_tokens
        
        return {
            'prompt': prompt,
            'context': optimized_context,
            'original_tokens': original_total,
            'optimized_tokens': optimized_total,
            'tokens_saved': original_total - optimized_total,
            'compression_ratio': (original_total - optimized_total) / original_total if original_total > 0 else 0,
            'breakdown': {
                'prompt_tokens': prompt_tokens,
                'original_context_tokens': context_tokens,
                'optimized_context_tokens': optimized_context_tokens
            }
        }


class TokenUsageTracker:
    """Track and compare token usage with and without TOON optimization."""
    
    def __init__(self):
        self.toon = TOON()
        self.sessions = []
        self.current_session = {
            'interactions': [],
            'total_tokens_original': 0,
            'total_tokens_optimized': 0,
            'total_tokens_saved': 0
        }
    
    def track_interaction(
        self,
        prompt: str,
        context: str,
        response: str,
        use_toon: bool = True,
        max_context_tokens: int = 1200,
        force_aggressive: bool = False
    ) -> Dict[str, Any]:
        """
        Track a single interaction and calculate token usage.
        
        Args:
            prompt: User's question
            context: Retrieved context
            response: LLM response
            use_toon: Whether TOON optimization was used
        
        Returns:
            Token usage statistics
        """
        # Calculate original tokens
        original_prompt_tokens = self.toon.count_tokens(prompt)
        original_context_tokens = self.toon.count_tokens(context)
        original_response_tokens = self.toon.count_tokens(response)
        original_total = original_prompt_tokens + original_context_tokens + original_response_tokens
        
        if use_toon:
            # Optimize and calculate optimized tokens
            optimized = self.toon.optimize_prompt(
                prompt,
                context,
                max_context_tokens=max_context_tokens,
                force_aggressive=force_aggressive
            )
            optimized_context_tokens = optimized['breakdown']['optimized_context_tokens']
            optimized_total = original_prompt_tokens + optimized_context_tokens + original_response_tokens
            tokens_saved = original_total - optimized_total
        else:
            optimized_context_tokens = original_context_tokens
            optimized_total = original_total
            tokens_saved = 0
        
        interaction = {
            'prompt': prompt[:100] + '...' if len(prompt) > 100 else prompt,
            'timestamp': None,  # Will be set by caller if needed
            'original_tokens': original_total,
            'optimized_tokens': optimized_total,
            'tokens_saved': tokens_saved,
            'compression_ratio': tokens_saved / original_total if original_total > 0 else 0,
            'breakdown': {
                'prompt': original_prompt_tokens,
                'context_original': original_context_tokens,
                'context_optimized': optimized_context_tokens,
                'response': original_response_tokens
            }
        }
        
        # Add to current session
        self.current_session['interactions'].append(interaction)
        self.current_session['total_tokens_original'] += original_total
        self.current_session['total_tokens_optimized'] += optimized_total
        self.current_session['total_tokens_saved'] += tokens_saved
        
        return interaction
    
    def get_session_stats(self) -> Dict[str, Any]:
        """Get statistics for current session."""
        total_original = self.current_session['total_tokens_original']
        total_optimized = self.current_session['total_tokens_optimized']
        total_saved = self.current_session['total_tokens_saved']
        
        return {
            'total_interactions': len(self.current_session['interactions']),
            'total_tokens_original': total_original,
            'total_tokens_optimized': total_optimized,
            'total_tokens_saved': total_saved,
            'average_tokens_saved': total_saved / len(self.current_session['interactions']) if self.current_session['interactions'] else 0,
            'overall_compression_ratio': total_saved / total_original if total_original > 0 else 0,
            'interactions': self.current_session['interactions']
        }
    
    def reset_session(self):
        """Reset current session tracking."""
        self.sessions.append(self.current_session.copy())
        self.current_session = {
            'interactions': [],
            'total_tokens_original': 0,
            'total_tokens_optimized': 0,
            'total_tokens_saved': 0
        }
