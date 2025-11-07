# Medical Report Processor

This is a Python app that processes medical reports by classifying them into different categories and redacting sensitive terms to preserve privacy. 

## Features

### Report classification / Medical Data Triage

Reports are classified into different categories such as:

- Discharge: Includes discharge summaries.
- Referral: Includes recommendations or referrals to a specialist.
- Results: Includes lab results, scans, review notes
- Summary: Includes clinical summaries and notes
- Other: Includes miscalleneous reports

### Medical Data Redaction

- Personal and sensitive terms are masked out from the reports to protect patient privacy. 
- The terms include third-party names and relationships such as mother, neighbour, or sister and sensitive/ trigger words such assault, violence or suicide. 

## Project Structure
- Core
    - classification.py - Contains the classification function.
    - redaction.py - Contains the redaction function used for redacting senstive terms and third-party names and relationships.
    - processor.py - Contains the function that extracts text, classifies and redacts personal and sensitive terms. It returns an updated report with the classification and the redacted text.
- main.py - Contains the main function that loads data from the input file and stores processed data int the putput file.
- input.json - Contains medical reports in JSON format.
- output.json - Contains processed medical reports.

## Set Up
1. This app can run in a global environment or a Python virtual environemnt
```
python -m venv venv
venv/Scripts/activate or venv/bin/activate
pip install -r requirements.txt

```

2. Install dependencies

```
pip install spacy 

python -m spacy download en_core_web_sm

```
2. Run the app:

```
python main.py

```

**Input example**

```
{
"report_id": "RPT001",
"patient_name": "John Smith",
"content": "Patient John Smith was seen for ongoing chest pain following a domestic abuse incident. Referral to cardiology recommended."
}

```
**Output example**

```
 {
        "report_id": "RPT001",
        "classification": "Referral",
        "redacted_text": "Patient John Smith was seen for ongoing chest pain following a [REDACTED] incident. Referral to cardiology recommended.",
        "redacted_terms": [
            "domestic abuse"
        ]
    }

```

## Design Decisions
- Using 3 files for 3 different functions (redaction, classification and processing reports) made it easy to maintain and debug. 

- I used rules for data redaction and classification because the reports have the same structure and there is a pre-defined list of terms that need to be redacted. Rules allow for simplicity and more control.

- I noticed that rules are not able to detect third-party names effectively. I also realized that hospital names and patient names were included in the redacted terms. I solved the problem by using Spacy to identify and retain entities such as patient name and hospital name.

#### Areas of Improvement

- A database for storing and tracking reports. This allows consistency of data and handling a large number of report data.

- Supporting reports written in other languages. Using AI to translate reports written in other languages to English. Allows inclusiveness, which is a principle of responsible AI.

- Adding unit tests with known keywords to ensure that sensitives terms are redacted correctly to avoid leakage of sensitive information, and patient names or hospital names are not redacted. Testing edge cases such as compound words, e.g; domestic violence, would be crucial in ensuaring data redaction accuracy.

- Transparency with use of AI. Letting users know how the system works, how the report data will be used and any potential limitaions. Explain the features of the data used to train the model.


#### AI VS Rules

##### Rules 
The medical reports have a simple and consistent structure. In this case, rules can be used to identify sensitive terms and third-party relationships.

It is easy to implement and understand, making it suitable for straightforward reports.
I used rules to identify sensitive terms and third-party relationships because there is a static keyword list. This makes the redaction task simple and explainable.

However, rules are not effective for complex reports with varying structures and formats.
Rules can also lead to false positives and negatives, which can result in sensitive information being leaked or not redacted properly.

##### AI

For reports that are more ambiguous and have varying structures and formats, AI would be more useful for medical redaction.
This is because AI can uses context to indentify sensitive terms and third-party names, which is not possible with rules.
AI can also learn from the data and improve over time, as well as handle reports that are written in different languages, which is not possible with rules.


#### Data Handling Concerns

- Personal and sensitive data could be leaked if there is a redaction error. Using automated tests and edge case validation can help reduce such risks.

- Medical data could be easily accessed or modified by unauthorized personnel. This can be prevented by storing the medical data in a secure environemnt that uses authentication and role-based access to ensure that only authorized personnel can access the medical data.

- Medical data should be handled in compliance with the General Data Protection Regulation(GDPR) by ensuring transparency. There should also be an option to deleted medical data after a certain period of time, e.g; 12 months. This helps protect patient privacy.


