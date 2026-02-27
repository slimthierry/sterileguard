"""
ICD-10 codes for nosocomial infection classification.
Reference: WHO International Classification of Diseases, 10th Revision.
"""

ICD10_INFECTION_CODES: dict[str, dict[str, str]] = {
    # Surgical site infections
    "T81.4": {
        "description": "Infection following a procedure",
        "category": "surgical_site",
    },
    "T81.41": {
        "description": "Infection following a procedure, superficial incisional surgical site",
        "category": "surgical_site",
    },
    "T81.42": {
        "description": "Infection following a procedure, deep incisional surgical site",
        "category": "surgical_site",
    },
    "T81.43": {
        "description": "Infection following a procedure, organ and space surgical site",
        "category": "surgical_site",
    },

    # Urinary tract infections
    "N39.0": {
        "description": "Urinary tract infection, site not specified",
        "category": "urinary",
    },
    "T83.51": {
        "description": "Infection and inflammatory reaction due to indwelling urethral catheter",
        "category": "urinary",
    },

    # Bloodstream infections
    "T80.211": {
        "description": "Bloodstream infection due to central venous catheter",
        "category": "bloodstream",
    },
    "A41.9": {
        "description": "Sepsis, unspecified organism",
        "category": "bloodstream",
    },
    "A41.01": {
        "description": "Sepsis due to Methicillin susceptible Staphylococcus aureus",
        "category": "bloodstream",
    },
    "A41.02": {
        "description": "Sepsis due to Methicillin resistant Staphylococcus aureus",
        "category": "bloodstream",
    },

    # Pneumonia / ventilator-associated
    "J95.851": {
        "description": "Ventilator associated pneumonia",
        "category": "pneumonia",
    },
    "J18.9": {
        "description": "Pneumonia, unspecified organism",
        "category": "pneumonia",
    },

    # C. difficile
    "A04.7": {
        "description": "Enterocolitis due to Clostridium difficile",
        "category": "other",
    },

    # MRSA
    "B95.62": {
        "description": "Methicillin resistant Staphylococcus aureus as cause of disease",
        "category": "other",
    },

    # Multi-drug resistant organisms
    "U82.1": {
        "description": "Resistance to methicillin",
        "category": "other",
    },
    "U83.0": {
        "description": "Resistance to vancomycin",
        "category": "other",
    },
}


COMMON_ORGANISMS = [
    "MRSA",
    "MSSA",
    "E. coli",
    "Klebsiella pneumoniae",
    "Pseudomonas aeruginosa",
    "Acinetobacter baumannii",
    "Enterococcus faecalis",
    "Enterococcus faecium (VRE)",
    "Clostridium difficile",
    "Candida albicans",
    "Candida auris",
    "Staphylococcus epidermidis",
    "Serratia marcescens",
    "Proteus mirabilis",
    "Stenotrophomonas maltophilia",
]


INFECTION_TYPES = [
    {"code": "surgical_site", "label": "Infection du site operatoire"},
    {"code": "urinary", "label": "Infection urinaire"},
    {"code": "bloodstream", "label": "Bacteriemie / Infection du sang"},
    {"code": "pneumonia", "label": "Pneumonie / Infection pulmonaire"},
    {"code": "other", "label": "Autre"},
]


def get_icd10_by_category(category: str) -> dict[str, dict[str, str]]:
    """Get all ICD-10 codes for a given infection category."""
    return {
        code: data
        for code, data in ICD10_INFECTION_CODES.items()
        if data["category"] == category
    }


def validate_icd10_code(code: str) -> bool:
    """Check if an ICD-10 code is valid for nosocomial infections."""
    return code in ICD10_INFECTION_CODES
