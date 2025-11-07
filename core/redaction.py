import re
from typing import List, Tuple
import spacy

# Load the English model from spaCy
nlp = spacy.load("en_core_web_sm")

sensitive_words = [
    'abortion', 'abuse', 'addiction', 'aids', 'assault', 'charged', 'chlamydia',
    'crime', 'criminal', 'dead', 'death', 'detain', 'detained', 'died', 'domestic abuse', 
    'fatal', 'felon', 'fight', 'genital', 'gonorrhoea', 'homicide', 'hpv',
    'illegal', 'incarcerated', 'incest', 'indecent assault', 'molest', 'murder',
    'mutilation', 'offender', 'parole', 'pregnancy', 'prison', 'probation', 'rape',
    'sex offender', 'sexual abuse', 'suicide', 'terminated', 'violence', 'domestic violence', 'sexual assault'
]

third_party_relationships = [
    'aunt', 'boss', 'boyfriend', 'brother', 'cousin', 'father', 'friend', 'girlfriend',
    'grandma', 'grandmother', 'grandpa', 'grandparent', 'husband', 'mom', 'mother',
    'neighbour', 'accuser', 'sibling', 'wife'
]

def redact(text: str, patient_name: str = "") -> Tuple[str, List[str]]:
    redacted_terms = []
    doc  = nlp(text)

    # Clean up text by normalizing white space.
    text = re.sub(r'\s+', ' ', text.strip())

    # Sort the words in the sensitive_words list by length, in descending order. This prevents partial matching.
    long_sensitive_words = sorted(sensitive_words, key=lambda w: len(w), reverse=True)

    # Change patient's name to lowercase for case-insensitive matching. Avoid redactiong patient's name. Store the names in a set for fast lookup.
    patient_data = set(data.lower() for data in patient_name.split())

    # Store entities that should not be redacted
    keep_entity = set()

    # Preserve patient name and hospital name
    for entity in doc.ents:
        if entity.label_ in ['PERSON', 'ORG']:
            entity_text = entity.text.strip()
            if all(data.lower() in patient_data for data in entity_text.lower().split()):
                keep_entity.add(entity_text)
            
            elif 'hospital' in entity_text.lower() or 'clinic' in entity_text.lower():
                keep_entity.add(entity_text)

    # redact sensitive words
    for word in long_sensitive_words:
        pattern = re.compile(re.escape(word), re.IGNORECASE)
        if re.search(pattern, text):
            redacted_terms.append(word)
            text = pattern.sub("[REDACTED]", text)
    
    # redact third-party relationships
    for relationship in third_party_relationships:
        pattern = re.compile(rf"\b{re.escape(relationship)}\b", re.IGNORECASE)
        if re.search(pattern, text):
            redacted_terms.append(relationship)
            text = pattern.sub("[REDACTED]", text)

    # Redact third-party names
    for entity in doc.ents:
        if entity.label_ in ['PERSON', 'ORG'] and entity.text not in keep_entity:
            redacted_terms.append(entity.text)
            text = text.replace(entity.text, "[REDACTED]")

    # Return the redacted text and the list of redacted terms
    return text, list(set(redacted_terms))


