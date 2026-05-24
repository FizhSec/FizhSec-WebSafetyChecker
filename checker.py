print("================================")
print("     FizhSec Website Checker"    )
print("================================")

website = input("Enter website: ")

print("\n[ ANALYZING WEBSITE ]")

risk_score = 0

# HTTPS CHECK
if website.startswith("https://"):
    print("HTTPS: SAFE ✅")
else:
    print("HTTPS: NOT SECURE ❌")
    risk_score += 40

# SUSPICIOUS KEYWORD CHECK
suspicious_keywords = [
    "login",
    "verify",
    "secure",
    "update",
    "banking",
    "bonus",
    "free",
    "gift"
]

found_keywords = []

for keyword in suspicious_keywords:
    if keyword in website.lower():
        found_keywords.append(keyword)

if found_keywords:
    print("\nSuspicious Keywords Detected ⚠️")
    
    for word in found_keywords:
        print(f"- {word}")
    
    risk_score += 30
else:
    print("\nNo suspicious keywords detected ✅")

# DOMAIN CHECK
suspicious_domains = [
    ".xyz",
    ".top",
    ".click",
    ".free"
]

found_domains = []

for domain in suspicious_domains:
    if domain in website.lower():
        found_domains.append(domain)

if found_domains:
    print("\nSuspicious Domain Extension ⚠️")
    
    for domain in found_domains:
        print(f"- {domain}")
    
    risk_score += 30
else:
    print("\nDomain extension looks normal ✅")

# FINAL RESULT
print("\n================================")
print("         FINAL RESULT")
print("================================")

print(f"Risk Score: {risk_score}/100")

if risk_score >= 70:
    print("RISK LEVEL: HIGH 🔴")
elif risk_score >= 40:
    print("RISK LEVEL: MEDIUM 🟡")
else:
    print("RISK LEVEL: LOW 🟢")