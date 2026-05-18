"""Utility functions for agent testing"""

import json
from typing import Any, Dict
from datetime import datetime


def log_agent_call(agent_name: str, prompt: str, result: Any) -> None:
    """Log agent call for debugging and analysis"""
    timestamp = datetime.now().isoformat()
    log_entry = {
        "timestamp": timestamp,
        "agent": agent_name,
        "prompt": prompt[:100] + "..." if len(prompt) > 100 else prompt,
        "result_type": type(result).__name__,
    }
    print(json.dumps(log_entry, indent=2))


def validate_agent_response(response: Dict[str, Any]) -> bool:
    """Validate agent response structure"""
    required_fields = ["success", "data", "timestamp"]
    return all(field in response for field in required_fields)


def format_agent_output(output: str, max_lines: int = 50) -> str:
    """Format and truncate agent output for readability"""
    lines = output.split("\n")
    if len(lines) > max_lines:
        return "\n".join(lines[:max_lines]) + f"\n... ({len(lines) - max_lines} more lines)"
    return output
