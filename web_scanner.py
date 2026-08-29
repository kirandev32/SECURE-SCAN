import requests

def scan_web(target):
    if not target.startswith(("http://", "https://")):
        target = "http://" + target

    findings = []

    try:
        response = requests.get(
            target,
            timeout=5,
            allow_redirects=True
        )

        headers = response.headers

        security_headers = {
            "X-Content-Type-Options":
                "Prevents MIME-type sniffing",

            "X-Frame-Options":
                "Helps prevent clickjacking",

            "Content-Security-Policy":
                "Helps reduce XSS attacks",

            "Strict-Transport-Security":
                "Enforces HTTPS"
        }

        for header, description in security_headers.items():

            if header not in headers:
                findings.append({
                    "issue": f"Missing {header}",
                    "severity": "Medium",
                    "description": description
                })

        if target.startswith("http://"):
            findings.append({
                "issue": "Website is using HTTP",
                "severity": "Medium",
                "description": "HTTPS is recommended for protecting data in transit."
            })

        return findings

    except requests.RequestException as e:
        return [{
            "issue": "Connection failed",
            "severity": "Low",
            "description": str(e)
        }]