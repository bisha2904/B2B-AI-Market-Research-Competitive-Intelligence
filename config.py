"""Shared constants. Edit VENDORS and ATTRIBUTES to match your questionnaire."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
SYN = ROOT / "data" / "synthetic"

VENDORS = [f"vendor_{c}" for c in "abcdefgh"]
IMPORTANCE = ["accuracy", "security", "integration", "explainability", "support", "price",
              "roadmap", "references", "data_residency", "customization", "time_to_value", "ecosystem"]
VENDOR_ATTRS = ["ease_of_deployment", "customization", "security_trust", "value", "innovation"]
BARRIERS = ["data_readiness", "skills", "governance", "hallucination", "regulation",
            "change_mgmt", "integration", "cost"]
SIZES = ["100-999", "1000-9999", "10000+"]
INDUSTRIES = ["Financial services", "Healthcare", "Retail", "Manufacturing", "Technology", "Telecom", "Public sector"]
SEED = 42
