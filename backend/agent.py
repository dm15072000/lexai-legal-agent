"""
LexAI - Legal AI Agent Backend
Powered by smolagents + Groq (LLaMA 3.3 70B)
"""

from smolagents import CodeAgent, DuckDuckGoSearchTool, FinalAnswerTool, LiteLLMModel, Tool, tool, VisitWebpageTool
import os


# ─────────────────────────────────────────────
# TOOLS
# ─────────────────────────────────────────────

@tool
def get_legal_definition(term: str) -> str:
    """
    Returns the legal definition of a common legal term.
    Args:
        term: The legal term to define (e.g., 'habeas corpus', 'tort', 'injunction').
    """
    definitions = {
        "habeas corpus": "A court order requiring a person under arrest to be brought before a judge. Protects against unlawful detention.",
        "tort": "A civil wrong that causes harm or loss, resulting in legal liability (e.g., negligence, defamation).",
        "injunction": "A court order requiring a party to do or stop doing a specific action.",
        "subpoena": "A legal document ordering someone to attend court or produce evidence.",
        "affidavit": "A written statement confirmed by oath, used as evidence in court.",
        "plaintiff": "The party who initiates a lawsuit in civil court.",
        "defendant": "The party accused or sued in a court proceeding.",
        "due process": "The legal requirement that the state must respect all legal rights owed to a person.",
        "burden of proof": "The obligation to present evidence to support one's claim in court.",
        "precedent": "A previous court decision used as a rule for future similar cases (stare decisis).",
        "statute of limitations": "The maximum time period after an event within which legal proceedings may be initiated.",
        "pro bono": "Legal work done voluntarily and without payment for the public good.",
    }
    result = definitions.get(term.lower())
    return result if result else f"Definition for '{term}' not found. Try searching with DuckDuckGo."


@tool
def classify_case_type(description: str) -> str:
    """
    Classifies a legal case into its type based on a description.
    Args:
        description: A short description of the legal situation.
    """
    description = description.lower()
    if any(w in description for w in ["murder", "theft", "assault", "robbery", "crime", "criminal"]):
        return "Criminal Law — The state prosecutes an individual for violating criminal statutes. May result in imprisonment or fines."
    elif any(w in description for w in ["contract", "breach", "agreement", "payment", "business"]):
        return "Contract Law — Involves disputes over legally binding agreements between parties."
    elif any(w in description for w in ["divorce", "custody", "marriage", "adoption", "family"]):
        return "Family Law — Covers domestic relations including marriage, divorce, and child custody."
    elif any(w in description for w in ["injury", "negligence", "accident", "damages", "hurt"]):
        return "Tort Law — Civil wrongs causing harm. The victim can sue for compensatory damages."
    elif any(w in description for w in ["property", "land", "estate", "lease", "tenant", "landlord"]):
        return "Property Law — Governs ownership and use of real and personal property."
    elif any(w in description for w in ["fired", "discrimination", "harassment", "workplace", "employer"]):
        return "Employment Law — Covers rights and duties in the employer-employee relationship."
    elif any(w in description for w in ["patent", "copyright", "trademark", "ip", "intellectual"]):
        return "Intellectual Property Law — Protects creations of the mind such as inventions, designs, and artistic works."
    else:
        return "General Civil Law — Could not determine specific category. Please consult a licensed attorney."


@tool
def get_jurisdiction_info(country: str) -> str:
    """
    Returns a brief overview of the legal system for a given country.
    Args:
        country: The name of the country (e.g., 'USA', 'UK', 'Germany').
    """
    jurisdictions = {
        "usa": "Common law system. Federal and state courts. Constitution is supreme law. Adversarial trial system with juries.",
        "uk": "Common law system. Parliamentary sovereignty. No single written constitution. Includes magistrate and crown courts.",
        "germany": "Civil law system based on Roman law. Written constitution (Basic Law). Federal Constitutional Court is highest authority.",
        "france": "Civil law system (Napoleonic Code). Separate administrative and judicial courts.",
        "india": "Common law system. Supreme Court at apex. Constitution is the supreme law.",
        "china": "Socialist legal system. National People's Congress is supreme.",
        "brazil": "Civil law system. Federal Constitution of 1988. Supreme Federal Tribunal is the highest court.",
        "australia": "Common law system. Federal and state courts. High Court of Australia is the apex court.",
    }
    result = jurisdictions.get(country.lower())
    return result if result else f"Jurisdiction info for '{country}' not available. Try the search tool."


class LegalDocumentDraftTool(Tool):
    name = "legal_document_drafter"
    description = "Generates a basic legal document template. Types: 'nda', 'cease and desist', 'simple contract', 'demand letter'."
    inputs = {
        "document_type": {
            "type": "string",
            "description": "Type of document: 'nda', 'cease and desist', 'simple contract', 'demand letter'.",
        }
    }
    output_type = "string"

    def forward(self, document_type: str):
        templates = {
            "nda": """NON-DISCLOSURE AGREEMENT (NDA)
================================
Date: [DATE]
Disclosing Party: [PARTY A], [ADDRESS]
Receiving Party:  [PARTY B], [ADDRESS]

1. CONFIDENTIAL INFORMATION: Receiving Party agrees not to disclose any confidential information.
2. OBLIGATIONS: Protect confidential information with the same care as your own.
3. TERM: This Agreement remains in effect for [X] years.
4. GOVERNING LAW: Laws of [STATE/COUNTRY].

Signature: ___________________  Date: ___________""",

            "cease and desist": """CEASE AND DESIST LETTER
========================
Date: [DATE]
From: [YOUR NAME], [ADDRESS]
To:   [RECIPIENT NAME], [ADDRESS]

RE: Demand to Cease and Desist [ACTIVITY]

You are hereby demanded to:
  1. IMMEDIATELY cease and desist from [ACTIVITY].
  2. Confirm compliance in writing within [X] days.

Failure to comply will result in legal action.

Sincerely, [YOUR NAME]""",

            "simple contract": """SIMPLE SERVICE AGREEMENT
=========================
Date: [DATE]
Client:   [CLIENT NAME], [ADDRESS]
Provider: [PROVIDER NAME], [ADDRESS]

SERVICES: [DESCRIBE SERVICES]
PAYMENT:  [AMOUNT] due by [DATE]
TIMELINE: Completed by [DATE]
TERMS:    Either party may terminate with [X] days notice.

Client Signature: ___________________  Date: ___________
Provider Signature: _________________  Date: ___________""",

            "demand letter": """DEMAND LETTER
==============
Date: [DATE]
From: [YOUR NAME], [ADDRESS]
To:   [RECIPIENT NAME], [ADDRESS]

I formally demand [DESCRIBE DEMAND].
Background: [DESCRIBE SITUATION]
Deadline: [DATE]

Failure to comply will result in legal action.
[YOUR NAME]"""
        }
        result = templates.get(document_type.lower())
        return result if result else "Template not found. Use: 'nda', 'cease and desist', 'simple contract', 'demand letter'."


# ─────────────────────────────────────────────
# AGENT FACTORY
# ─────────────────────────────────────────────

def create_agent():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not set.")

    model = LiteLLMModel(
        model_id="groq/llama-3.3-70b-versatile",
        api_key=api_key
    )

    agent = CodeAgent(
        tools=[
            DuckDuckGoSearchTool(),
            VisitWebpageTool(),
            get_legal_definition,
            classify_case_type,
            get_jurisdiction_info,
            LegalDocumentDraftTool(),
            FinalAnswerTool(),
        ],
        model=model,
        max_steps=10,
        verbosity_level=1
    )
    return agent


def run_query(query: str) -> str:
    agent = create_agent()
    result = agent.run(query)
    return str(result)
