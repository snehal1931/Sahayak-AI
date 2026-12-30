def check_eligibility(user, scheme_rules):
    results = {
        "status": "potentially_eligible",
        "reasons": [],
        "missing_information": []
    }

    for field, rule in scheme_rules.items():
        user_value = user.get(field)

        if user_value is None:
            results["missing_information"].append(field)
            continue

        if "min" in rule and user_value < rule["min"]:
            results["reasons"].append(
                f"{field} must be at least {rule['min']}"
            )

        if "max" in rule and user_value > rule["max"]:
            results["reasons"].append(
                f"{field} must not exceed {rule['max']}"
            )

        if "in" in rule and user_value not in rule["in"]:
            results["reasons"].append(
                f"{field} must be one of {rule['in']}"
            )

    if results["reasons"]:
        results["status"] = "not_eligible"

    elif results["missing_information"]:
        results["status"] = "insufficient_information"

    return results
