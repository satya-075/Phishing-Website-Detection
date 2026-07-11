import re
from urllib.parse import urlparse


def extract_features(url):
    parsed = urlparse(url)

    domain = parsed.netloc.lower()
    path = parsed.path.lower()
    full_url = url.lower()

    features = {

        # Basic Features
        "URLLength": len(url),
        "DomainLength": len(domain),
        "IsHTTPS": 1 if parsed.scheme == "https" else 0,
        "IsDomainIP": 1 if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain) else 0,

        # Domain Features
        "NoOfSubDomain": max(0, len(domain.split(".")) - 2),

        # Character Counts
        "NoOfLettersInURL": sum(c.isalpha() for c in url),
        "NoOfDegitsInURL": sum(c.isdigit() for c in url),

        # Symbol Counts
        "NoOfDots": url.count("."),
        "NoOfSlash": url.count("/"),
        "NoOfHyphen": url.count("-"),
        "NoOfEqualsInURL": url.count("="),
        "NoOfQMarkInURL": url.count("?"),
        "NoOfAmpersandInURL": url.count("&"),

        "NoOfOtherSpecialCharsInURL":
            sum(url.count(ch) for ch in ['@', '%', '_', '~', '#', '$', '*', '+', ',', ';', '!']),

        # Keyword Features
        "HasLogin": 1 if "login" in full_url else 0,
        "HasVerify": 1 if "verify" in full_url else 0,
        "HasSecure": 1 if "secure" in full_url else 0,
        "HasAccount": 1 if "account" in full_url else 0,
        "HasBank": 1 if "bank" in full_url else 0,
        "HasPay": 1 if ("pay" in full_url or "paypal" in full_url) else 0,

        # Suspicious URL Tricks
        "HasAtSymbol": 1 if "@" in url else 0,
        "HasDoubleSlashInPath": 1 if "//" in path else 0,
        "HasHexCharacters": 1 if "%2f" in full_url or "%3a" in full_url else 0,
        "HasURLShortener": 1 if any(short in domain for short in [
            "bit.ly", "tinyurl", "goo.gl", "t.co",
            "is.gd", "ow.ly", "buff.ly", "cutt.ly"
        ]) else 0
    }

    return features