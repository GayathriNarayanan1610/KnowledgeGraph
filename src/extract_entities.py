import re

def extract_entities(text):

    claims = re.findall(r"Claim:(.*)", text)
    evidence = re.findall(r"Evidence:(.*)", text)
    components = re.findall(r"Component:(.*)", text)

    return claims, evidence, components