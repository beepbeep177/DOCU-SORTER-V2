#!/usr/bin/env python3
"""
Token Counter for Document Processing
Tracks input/output tokens and costs for AI processing
"""

import re
from datetime import datetime

class TokenCounter:
    def __init__(self):
        self.input_tokens = 0
        self.output_tokens = 0
        self.total_tokens = 0
        self.cost_per_1k_tokens = 0.002  # Example: $0.002 per 1K tokens
        
    def count_tokens(self, text):
        """Simple token estimation: ~4 chars per token"""
        if not text:
            return 0
        # Remove extra whitespace and count
        clean_text = re.sub(r'\s+', ' ', text.strip())
        return len(clean_text) // 4
    
    def add_input_tokens(self, text):
        """Count and add input tokens"""
        tokens = self.count_tokens(text)
        self.input_tokens += tokens
        self.total_tokens += tokens
        return tokens
    
    def add_output_tokens(self, text):
        """Count and add output tokens"""
        tokens = self.count_tokens(text)
        self.output_tokens += tokens
        self.total_tokens += tokens
        return tokens
    
    def get_cost_estimate(self):
        """Calculate estimated cost"""
        return (self.total_tokens / 1000) * self.cost_per_1k_tokens
    
    def get_stats(self):
        """Get token usage statistics"""
        return {
            'input_tokens': self.input_tokens,
            'output_tokens': self.output_tokens,
            'total_tokens': self.total_tokens,
            'estimated_cost': round(self.get_cost_estimate(), 4),
            'timestamp': datetime.now().isoformat()
        }
    
    def reset(self):
        """Reset counters"""
        self.input_tokens = 0
        self.output_tokens = 0
        self.total_tokens = 0