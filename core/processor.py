from core.classification import classify_report
from core.redaction import redact

def process_report(report: dict) -> dict:

    # Extract the text from the report
    text = report['content']

    # Classify the report
    classification = classify_report(text)

    # Redact sensitive information from the text
    redacted_text, redacted_terms = redact(text, patient_name=report['patient_name'])

    # Update the report with classification and redacted text
    processed_report = {
        'report_id': report['report_id'],
        'classification': classification,
        'redacted_text': redacted_text,
        'redacted_terms': redacted_terms
          }

    return processed_report