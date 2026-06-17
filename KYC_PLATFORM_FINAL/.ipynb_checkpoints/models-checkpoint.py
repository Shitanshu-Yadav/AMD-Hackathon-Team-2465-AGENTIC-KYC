from pydantic import BaseModel
from typing import Optional


class ExtractedKYC(BaseModel):

    name: str
    pan: str
    dob: str


class KYCValidationResult(BaseModel):

    status: str
    reason: str


class BankVerificationResult(BaseModel):

    verified: bool
    verification_score: int


class RiskResult(BaseModel):

    risk_level: str


class FraudResult(BaseModel):

    fraud_score: int
    fraud_risk: str


class DecisionResult(BaseModel):

    decision: str
    reason: str


class LLMExplanation(BaseModel):

    explanation: str