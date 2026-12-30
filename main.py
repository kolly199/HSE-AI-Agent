from investigation import (
    collect_incident,
    analyse_5m,
    corrective_actions,
    generate_report
)

from ai_engine import analyse_incident_with_ai
from report_export import export_report


def main():

    print("\n" + "=" * 60)
    print("WELCOME TO HSE AI AGENT")
    print("Incident Investigation and Reporting System")
    print("=" * 60)

    # STEP 1: Collect incident information
    incident = collect_incident()

    # STEP 2: Conduct 5M investigation
    findings = analyse_5m()

    # STEP 3: Collect corrective and preventive actions
    actions = corrective_actions()

    # STEP 4: Generate standard investigation report
    print("\nGenerating standard investigation report...")

    generate_report(incident, findings, actions)

    # STEP 5: Run AI-powered investigation analysis
    print("\n" + "=" * 60)
    print("AI-POWERED HSE INCIDENT ANALYSIS")
    print("=" * 60)

    ai_analysis = analyse_incident_with_ai(
        incident,
        findings,
        actions
    )

    print("\nAI INVESTIGATION FINDINGS:\n")
    print(ai_analysis)

    # STEP 6: Export investigation report to Word
    print("\nGenerating Microsoft Word report...")

    try:
        filename = export_report(
            incident,
            findings,
            actions,
            ai_analysis
        )

        print("\nWORD REPORT GENERATED SUCCESSFULLY!")
        print(f"File name: {filename}")
        print("Check your HSE-AI-AGENT project folder.")

    except Exception as error:
        print(f"\nWord report generation failed: {error}")

    print("\n" + "=" * 60)
    print("END OF HSE AI INVESTIGATION")
    print("=" * 60)


if __name__ == "__main__":
    main()