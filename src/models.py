from typing import List, Optional
from dataclasses import dataclass
from enum import Enum

class UrgencyLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class DomainCategory(str, Enum):
    MEDICAL_EXPRESS = "MEDICAL_EXPRESS"
    URGENT = "URGENT"
    ESSENTIAL_DELIVERY = "ESSENTIAL_DELIVERY"
    FOOD_EXPRESS = "FOOD_EXPRESS"
    FRAGILE = "FRAGILE"
    HEAVY_DUTY = "HEAVY_DUTY"
    STANDARD = "STANDARD"

@dataclass
class DeliveryInput:
    package_description: str
    pickup_location: str
    delivery_location: str

@dataclass
class ContextAnalysis:
    domain: DomainCategory
    detected_keywords: List[str]
    is_human_dependent: bool

@dataclass
class RiskProfile:
    harm_severity: int      # 0-10
    vulnerability: int      # 0-10
    time_sensitivity: int   # 0-10

@dataclass
class EthicalScore:
    harm_score: float
    vulnerability_score: float
    time_score: float
    total_score: float

@dataclass
class DeliveryDecision:
    priority_level: int     # 1 (Critical), 2 (High), 3 (Normal)
    requires_approval: bool
    explanation: str
    context: ContextAnalysis
    risk: RiskProfile
    score: EthicalScore
