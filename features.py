import re
import math
import tldextract
from urllib.parse import urlparse
from bs4 import BeautifulSoup

SUSPICIOUS_KEYWORDS = [
    "login", "verify", "update", "secure", "account", "bank", "paypal", "amazon",
    "billing", "payment", "security", "confirm", "signin", "credential"
]

def has_ip_address(netloc: str) -> int:
    # Checks IPv4 in hostname
    ip_pattern = r"^(?:\d{1,3}\.){3}\d{1,3}$"
    return int(re.match(ip_pattern, netloc) is not None)

def count_special_chars(url: str) -> int:
    specials = ['@', '-', '_', '?', '=', '.', '#', '%', '+', '$', '!']
    return sum(url.count(ch) for ch in specials)

def https_used(parsed):
    return int(parsed.scheme.lower() == "https")

def count_subdomains(netloc: str) -> int:
    ext = tldextract.extract(netloc)
    subs = ext.subdomain.split('.') if ext.subdomain else []
    return len([s for s in subs if s])

def contains_suspicious_keywords(url: str) -> int:
    url_lower = url.lower()
    return int(any(k in url_lower for k in SUSPICIOUS_KEYWORDS))

def url_entropy(url: str) -> float:
    # Shannon entropy of characters in URL
    if not url:
        return 0.0
    freq = {ch: url.count(ch) for ch in set(url)}
    length = len(url)
    entropy = -sum((c/length) * math.log2(c/length) for c in freq.values())
    return entropy

def has_at_symbol(url: str) -> int:
    return int('@' in url)

def has_double_slash_in_path(parsed) -> int:
    # Beyond protocol part
    path = parsed.path or ""
    return int('//' in path)

def is_shortened_domain(netloc: str) -> int:
    # Common shorteners often used in phishing
    shorteners = {"bit.ly", "goo.gl", "t.co", "tinyurl.com", "ow.ly", "is.gd", "buff.ly"}
    return int(netloc.lower() in shorteners)

def domain_length(netloc: str) -> int:
    return len(netloc)

def path_length(parsed) -> int:
    return len(parsed.path or "")

def query_length(parsed) -> int:
    return len(parsed.query or "")

def count_digits(url: str) -> int:
    return sum(ch.isdigit() for ch in url)

def extract_features_from_url(url: str) -> dict:
    # Basic cleanup (BeautifulSoup not really necessary here; included per requirement)
    soup = BeautifulSoup(url, "html.parser")
    clean_url = soup.get_text()  # no-op for URL strings, but safe

    parsed = urlparse(clean_url)
    netloc = parsed.netloc or parsed.path  # handle URLs without scheme

    feats = {
        "url_length": len(clean_url),
        "domain_length": domain_length(netloc),
        "path_length": path_length(parsed),
        "query_length": query_length(parsed),
        "count_special_chars": count_special_chars(clean_url),
        "https_used": https_used(parsed),
        "count_subdomains": count_subdomains(netloc),
        "contains_suspicious_keywords": contains_suspicious_keywords(clean_url),
        "url_entropy": url_entropy(clean_url),
        "has_at_symbol": has_at_symbol(clean_url),
        "has_double_slash_in_path": has_double_slash_in_path(parsed),
        "has_ip_address": has_ip_address(netloc),
        "is_shortened_domain": is_shortened_domain(netloc),
        "count_digits": count_digits(clean_url),
    }
    return feats

FEATURE_ORDER = [
    "url_length",
    "domain_length",
    "path_length",
    "query_length",
    "count_special_chars",
    "https_used",
    "count_subdomains",
    "contains_suspicious_keywords",
    "url_entropy",
    "has_at_symbol",
    "has_double_slash_in_path",
    "has_ip_address",
    "is_shortened_domain",
    "count_digits",
]

def vectorize_features(feature_dict: dict):
    # Return list in fixed order
    return [feature_dict[name] for name in FEATURE_ORDER]
