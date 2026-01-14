from __future__ import annotations
from typing import List,Optional,Dict,Any
from pydantic import BaseModel,Field

class EvidenceItem(BaseModel):
    claim: str
    support: str
    source: str
    confidence: float = Field(default=0.7, ge=0, le=1)

class Plan(BaseModel):
    goal: str
    research_questions: List[str]
    steps: List[str]

class AgentState(BaseModel):
    user_query: str
    plan: Optional[Plan] = None
    evidence: List[EvidenceItem] = Field(default_factory=list)
    final_report: Optional[str] = None
    issues: List[str] = Field(default_factory=list)
    meta: Dict[str, Any] = Field(default_factory=dict)