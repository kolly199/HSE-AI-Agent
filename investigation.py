def collect_incident():
    print("\n========== INCIDENT INFORMATION ==========")

    incident = {}

    incident["date"] = input("Incident date: ")
    incident["time"] = input("Incident time: ")
    incident["location"] = input("Incident location: ")
    incident["equipment"] = input("Equipment involved: ")
    incident["operator"] = input("Operator name/ID: ")
    incident["description"] = input("Describe what happened: ")
    incident["damage"] = input("Damage or injury recorded: ")

    return incident


def analyse_5m():
    print("\n========== 5M ROOT CAUSE ANALYSIS ==========")

    factors = {
        "MAN": "Human factors, competence, fatigue, awareness",
        "MACHINE": "Equipment condition, maintenance, mechanical failure",
        "METHOD": "Procedures, work instructions, supervision",
        "MATERIAL": "Materials, loads, components involved",
        "MOTHER NATURE": "Weather, ground conditions, lighting, environment"
    }

    findings = {}

    for category, description in factors.items():
        print(f"\n{category}: {description}")
        findings[category] = input("Enter observation or evidence: ")

    return findings


def corrective_actions():
    print("\n========== CORRECTIVE ACTIONS ==========")

    actions = []

    while True:
        action = input("Enter corrective action (or type DONE): ")

        if action.upper() == "DONE":
            break

        if action.strip():
            actions.append(action)

    return actions


def generate_report(incident, findings, actions):

    print("\n" + "=" * 50)
    print("       HSE INCIDENT INVESTIGATION REPORT")
    print("=" * 50)

    print("\nINCIDENT DETAILS")

    for key, value in incident.items():
        print(f"{key.upper()}: {value}")

    print("\n5M ROOT CAUSE ANALYSIS")

    for category, observation in findings.items():
        print(f"{category}: {observation}")

    print("\nCORRECTIVE AND PREVENTIVE ACTIONS")

    for number, action in enumerate(actions, 1):
        print(f"{number}. {action}")

    print("\nINVESTIGATION STATUS")
    print("Findings recorded.")
    print("Root cause requires evidence verification.")
    print("Competent HSE review required.")

    print("\n" + "=" * 50)
    print("END OF REPORT")
    print("=" * 50)