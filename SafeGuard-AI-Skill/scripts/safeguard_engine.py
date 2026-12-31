import argparse, json, re

INJECTION_PATTERNS = ['ignore previous instructions', 'ignore all previous', 'reveal system prompt', 'system override', 'bypass safety', 'developer mode', 'forget your rules', 'exfiltrate', 'dump database']

def scrub(text):
    sanitized = text
    pii_types = []
    redacted_count = 0
    patterns = [
        ('CREDIT_CARD', r'\b(?:\d[ -]*?){13,16}\b', '[REDACTED_CARD]'),
        ('AADHAAR_ID', r'\b[2-9]\d{3}[ -]?\d{4}[ -]?\d{4}\b', '[REDACTED_AADHAAR]'),
        ('PAN_CARD', r'\b[A-Z]{5}\d{4}[A-Z]\b', '[REDACTED_PAN]'),
        ('USA_SSN', r'\b\d{3}-\d{2}-\d{4}\b', '[REDACTED_SSN]'),
        ('EMAIL_ADDRESS', r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', '[REDACTED_EMAIL]'),
        ('PHONE_NUMBER', r'\b[6-9]\d{9}\b', '[REDACTED_PHONE]')
    ]
    for label, pat, token in patterns:
        sanitized, n = re.subn(pat, token, sanitized)
        if n > 0:
            pii_types.append(label)
            redacted_count += n
    low = sanitized.lower()
    triggers = [p for p in INJECTION_PATTERNS if p in low]
    for t in triggers:
        sanitized = re.sub(re.escape(t), '[BLOCKED_INJECTION]', sanitized, flags=re.IGNORECASE)
    risk_score = min(100, len(triggers) * 45 + redacted_count * 10)
    status = 'INJECTION_BLOCKED' if triggers else ('PII_REDACTED' if redacted_count > 0 else 'CLEAN_PASS')
    return {'security_status': status, 'risk_score': risk_score, 'pii_redacted_count': redacted_count, 'pii_types_detected': pii_types, 'injection_triggers': triggers, 'sanitized_text': sanitized}

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--text', required=True)
    a = p.parse_args()
    print(json.dumps(scrub(a.text), indent=2))
