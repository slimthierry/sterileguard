"""
Sterilization protocol definitions and validation utilities.
Defines standard parameters for each sterilization method.
"""

STERILIZATION_PROTOCOLS = {
    "steam": {
        "label": "Vapeur d'eau (autoclavage)",
        "description": "Sterilisation par vapeur saturee sous pression",
        "standard_temperature_celsius": 134.0,
        "min_temperature_celsius": 121.0,
        "max_temperature_celsius": 138.0,
        "standard_pressure_bar": 2.1,
        "min_pressure_bar": 1.0,
        "max_pressure_bar": 3.0,
        "standard_duration_minutes": 18,
        "min_duration_minutes": 3,
        "max_duration_minutes": 60,
        "suitable_for": ["surgical", "dental", "general"],
    },
    "plasma": {
        "label": "Plasma de peroxyde d'hydrogene",
        "description": "Sterilisation basse temperature par plasma H2O2",
        "standard_temperature_celsius": 50.0,
        "min_temperature_celsius": 40.0,
        "max_temperature_celsius": 60.0,
        "standard_pressure_bar": 0.5,
        "min_pressure_bar": 0.1,
        "max_pressure_bar": 1.0,
        "standard_duration_minutes": 45,
        "min_duration_minutes": 28,
        "max_duration_minutes": 75,
        "suitable_for": ["endoscope", "ophthalmic", "electronic"],
    },
    "eto": {
        "label": "Oxyde d'ethylene (EtO)",
        "description": "Sterilisation par gaz oxyde d'ethylene",
        "standard_temperature_celsius": 55.0,
        "min_temperature_celsius": 37.0,
        "max_temperature_celsius": 63.0,
        "standard_pressure_bar": 1.0,
        "min_pressure_bar": 0.5,
        "max_pressure_bar": 1.5,
        "standard_duration_minutes": 180,
        "min_duration_minutes": 60,
        "max_duration_minutes": 720,
        "suitable_for": ["endoscope", "electronic", "plastic"],
    },
    "dry_heat": {
        "label": "Chaleur seche",
        "description": "Sterilisation par air chaud (Poupinel)",
        "standard_temperature_celsius": 170.0,
        "min_temperature_celsius": 160.0,
        "max_temperature_celsius": 180.0,
        "standard_pressure_bar": 1.0,
        "min_pressure_bar": 1.0,
        "max_pressure_bar": 1.0,
        "standard_duration_minutes": 60,
        "min_duration_minutes": 30,
        "max_duration_minutes": 120,
        "suitable_for": ["surgical", "dental", "glass"],
    },
}

INDICATOR_RESULTS = ["pending", "passed", "failed"]

CYCLE_STATUSES = ["in_progress", "completed", "validated", "failed"]

INSTRUMENT_STATUSES = ["in_use", "available", "in_sterilization", "maintenance", "retired"]

INSTRUMENT_TYPES = [
    {"code": "surgical", "label": "Chirurgical"},
    {"code": "endoscope", "label": "Endoscope"},
    {"code": "dental", "label": "Dentaire"},
    {"code": "ophthalmic", "label": "Ophtalmique"},
]


def validate_cycle_parameters(
    cycle_type: str,
    temperature: float,
    pressure: float,
    duration: int,
) -> dict[str, list[str]]:
    """
    Validate sterilization cycle parameters against protocol standards.

    Returns:
        Dictionary with 'errors' and 'warnings' lists.
    """
    errors = []
    warnings = []

    protocol = STERILIZATION_PROTOCOLS.get(cycle_type)
    if not protocol:
        errors.append(f"Type de cycle inconnu : {cycle_type}")
        return {"errors": errors, "warnings": warnings}

    if temperature < protocol["min_temperature_celsius"]:
        errors.append(
            f"Temperature {temperature}C inferieure au minimum {protocol['min_temperature_celsius']}C"
        )
    elif temperature > protocol["max_temperature_celsius"]:
        errors.append(
            f"Temperature {temperature}C superieure au maximum {protocol['max_temperature_celsius']}C"
        )
    elif temperature != protocol["standard_temperature_celsius"]:
        warnings.append(
            f"Temperature {temperature}C differente du standard {protocol['standard_temperature_celsius']}C"
        )

    if pressure < protocol["min_pressure_bar"]:
        errors.append(
            f"Pression {pressure}bar inferieure au minimum {protocol['min_pressure_bar']}bar"
        )
    elif pressure > protocol["max_pressure_bar"]:
        errors.append(
            f"Pression {pressure}bar superieure au maximum {protocol['max_pressure_bar']}bar"
        )

    if duration < protocol["min_duration_minutes"]:
        errors.append(
            f"Duree {duration}min inferieure au minimum {protocol['min_duration_minutes']}min"
        )
    elif duration > protocol["max_duration_minutes"]:
        warnings.append(
            f"Duree {duration}min superieure au maximum recommande {protocol['max_duration_minutes']}min"
        )

    return {"errors": errors, "warnings": warnings}
