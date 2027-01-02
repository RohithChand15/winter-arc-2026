from urllib.parse import urlparse
import ipaddress


def check_url(url):
    url = url.strip()

    if not url:
        return {
            "score": 0,
            "risk": "Invalid",
            "findings": ["Please enter a URL."]
        }

    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname
    findings = []
    score = 0

    if parsed.scheme not in ("http", "https"):
        findings.append("Unusual or unsupported URL scheme.")
        score += 2

    if not hostname:
        return {
            "score": score,
            "risk": "Invalid",
            "findings": ["The URL does not contain a valid hostname."]
        }

    if parsed.scheme == "http":
        findings.append("The URL does not use HTTPS.")
        score += 1

    try:
        ipaddress.ip_address(hostname)
        findings.append("The website uses an IP address instead of a domain name.")
        score += 2
    except ValueError:
        pass

    if parsed.username or parsed.password:
        findings.append("The URL contains login information before the hostname.")
        score += 2

    suspicious_words = [
        "login", "verify", "account", "password",
        "banking", "secure", "update"
    ]

    for word in suspicious_words:
        if word in url.lower():
            findings.append(f"Suspicious keyword found: {word}")
            score += 1

    if len(url) > 100:
        findings.append("The URL is unusually long.")
        score += 1

    if hostname.lower().startswith("xn--") or ".xn--" in hostname.lower():
        findings.append("The domain contains an internationalised/punycode label.")
        score += 2

    if not findings:
        findings.append("No obvious warning signs found by these basic checks.")

    if score >= 4:
        risk = "High"
    elif score >= 2:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "score": score,
        "risk": risk,
        "findings": findings
    }