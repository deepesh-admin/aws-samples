"""
Medical Agent - A healthcare assistant using Strands Agents SDK.

This module provides a medical agent specialized in medical terminology
and healthcare-related questions.
"""

from .agent import create_medical_agent, MEDICAL_SYSTEM_PROMPT

__all__ = ["create_medical_agent", "MEDICAL_SYSTEM_PROMPT"]
