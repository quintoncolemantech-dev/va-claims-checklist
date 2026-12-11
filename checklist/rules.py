"""What each claim type usually needs.

Form numbers come from VA.gov. This is an organizing aid for a VSO, not legal
advice: always confirm current requirements on VA.gov before filing.
"""
COMMON = {
    "dd214": "DD214 or other separation document",
}

CLAIM_TYPES = {
    "initial": {
        "label": "Initial disability compensation",
        "form": "VA Form 21-526EZ",
        "needs": {
            **COMMON,
            "current_diagnosis": "Medical evidence of a current condition",
            "in_service_event": "Evidence of the in-service event, injury or illness (e.g. service treatment records)",
            "nexus": "Evidence linking the condition to service (e.g. a medical opinion)",
        },
        "tips": ["File an Intent to File (VA Form 21-0966) first to protect the effective date."],
    },
    "ptsd": {
        "label": "Mental health condition from an in-service event",
        "form": "VA Form 21-526EZ + VA Form 21-0781",
        "needs": {
            **COMMON,
            "current_diagnosis": "Medical evidence of a current condition",
            "stressor_statement": "Statement about the in-service event (VA Form 21-0781)",
        },
        "tips": ["Buddy statements (VA Form 21-10210) can support the event."],
    },
    "increase": {
        "label": "Increase for a service-connected condition",
        "form": "VA Form 21-526EZ",
        "needs": {
            "recent_treatment": "Recent medical records showing the condition got worse",
        },
        "tips": ["Note how the condition now limits work and daily life."],
    },
    "supplemental": {
        "label": "Supplemental claim after a denial",
        "form": "VA Form 20-0995",
        "needs": {
            "decision_letter": "The VA decision being challenged",
            "new_relevant_evidence": "New and relevant evidence not considered before",
        },
        "tips": ["Without new and relevant evidence, consider Higher-Level Review (VA Form 20-0996) instead."],
    },
}
