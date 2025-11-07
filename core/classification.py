report_classification = { 'Summary' :['clinical summary','notes','overall condition'], 
                          'Discharge':['discharged', 'discharge summary', 'on discharge', 'discharging'],
                          'Referral':['referred to','referral to','was referred','refer'],
                          'Results':['lab results','blood test','ct scan','mri','report shows','findings','review',], 
                          'Other' :[]
                          }

def classify_report(text: str) -> str:
    
    #change text to lower case for case-insensitive matching
    text_lower = text.lower()

    # Check for keywords in the text to classify the report
    for classification, keywords in report_classification.items():
        for keyword in keywords:
            if keyword in text_lower:
                return classification
    
    # If no keywords match, return 'Other'
    return 'Other'