'''
import base64
import time
import json
import hmac
import hashlib

def b64url_decode(data):
    data += '=' * (-len(data) % 4)
    return base64.urlsafe_b64decode(data)

def b64url_encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b'=')

def decode_jwt(token):
    header_b64, payload_b64, signature_b64 = token.split(".")
    header = json.loads(b64url_decode(header_b64))
    payload = json.loads(b64url_decode(payload_b64))
    signature = b64url_decode(signature_b64)
    return header, payload, signature, header_b64, payload_b64, signature_b64

def verify_signature(header_b64, payload_b64, signature_b64, secret, alg):
    signing_input = f"{header_b64}.{payload_b64}".encode()

    hash_map = {
        "HS256": hashlib.sha256,
        "HS384": hashlib.sha384,
        "HS512": hashlib.sha512
    }

    if alg not in hash_map:
        print(f"[X] Unsupported HMAC algorithm: {alg}")
        return False

    expected_sig = hmac.new(
        key=secret.encode(),
        msg=signing_input,
        digestmod=hash_map[alg]
    ).digest()

    expected_sig_b64 = b64url_encode(expected_sig).decode()

    return hmac.compare_digest(expected_sig_b64, signature_b64)



# --- Security checks ---
def check_alg_none(header):
    if header.get("alg") == "none":
        print("[!] VULNERABILITY: Token uses alg='none' (no signature).")

def check_weak_alg(header):
    alg = header.get("alg", "")
    if alg.startswith("HS"):
        print(f"[!] WARNING: Using {alg}. Symmetric keys are weaker than RS256.")

def check_exp(payload):
    now = int(time.time())
    exp = payload.get("exp")
    if exp and exp < now:
        print("[!] VULNERABILITY: Token is expired!")
    else:
        print("[+] Token is not expired.")

def check_iat(payload):
    if "iat" not in payload:
        print("[!] WARNING: No 'iat' claim.")

def check_missing_claims(payload):
    for c in ("iss", "aud"):
        if c not in payload:
            print(f"[!] WARNING: Missing claim '{c}'")

def print_summary(header, payload, signature_valid):
    print("\n==== JWT Security Assessment ====")
    print(f"Algorithm: {header.get('alg', 'unknown')}")
    print("Signature:", "VALID" if signature_valid else "INVALID")

    exp = payload.get("exp", 0)
    now = int(time.time())
    expired = exp and exp < now

    print("Token Status:", "EXPIRED" if expired else "VALID (not expired)")

    missing = [c for c in ("iss", "aud") if c not in payload]
    print("Missing Claims:", ", ".join(missing) if missing else "None")

    if not signature_valid or expired or missing:
        print("Overall Risk: HIGH")
    else:
        print("Overall Risk: LOW")
    print("================================")


def analyze_jwt(header, payload, signature_valid):
    print("\n=== Security Analysis ===")
    check_alg_none(header)
    check_weak_alg(header)
    check_exp(payload)
    check_iat(payload)
    check_missing_claims(payload)
    print_summary(header, payload, signature_valid)

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="JWT Security Analyzer — decodes, verifies, and checks for common vulnerabilities."
    )

    parser.add_argument("--token", "-t", required=True)
    parser.add_argument("--secret", "-s", default="")
    args = parser.parse_args()

    try:
        header, payload, signature, h_b64, p_b64, s_b64 = decode_jwt(args.token)
    except Exception as e:
        print("[X] Failed to decode token:", e)
        exit(1)

    print("\nHEADER:", header)
    print("PAYLOAD:", payload)

    alg = header.get("alg", "")

    if alg.startswith("HS"):
        signature_valid = verify_signature(h_b64, p_b64, s_b64, args.secret, alg)
        print("SIGNATURE VALID?", signature_valid)
    else:
        print(f"Signature verification skipped for non-HMAC algorithm: {alg}")
        signature_valid = False

    analyze_jwt(header, payload, signature_valid)
'''
import base64
import time
import json
import hmac
import hashlib

# --- Colors ---
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


def b64url_decode(data):
    data += '=' * (-len(data) % 4)
    return base64.urlsafe_b64decode(data)

def b64url_encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b'=')

def decode_jwt(token):
    header_b64, payload_b64, signature_b64 = token.split(".")
    header = json.loads(b64url_decode(header_b64))
    payload = json.loads(b64url_decode(payload_b64))
    signature = b64url_decode(signature_b64)
    return header, payload, signature, header_b64, payload_b64, signature_b64

def verify_signature(header_b64, payload_b64, signature_b64, secret, alg):
    signing_input = f"{header_b64}.{payload_b64}".encode()

    hash_map = {
        "HS256": hashlib.sha256,
        "HS384": hashlib.sha384,
        "HS512": hashlib.sha512
    }

    if alg not in hash_map:
        print(f"{RED}[X] Unsupported HMAC algorithm: {alg}{RESET}")
        return False

    expected_sig = hmac.new(
        key=secret.encode(),
        msg=signing_input,
        digestmod=hash_map[alg]
    ).digest()

    expected_sig_b64 = b64url_encode(expected_sig).decode()

    return hmac.compare_digest(expected_sig_b64, signature_b64)


# --- Security checks ---

def check_alg_none(header):
    if header.get("alg") == "none":
        print(f"{RED}[!] VULNERABILITY: Token uses alg='none' (no signature).{RESET}")

def check_weak_alg(header):
    alg = header.get("alg", "")
    if alg.startswith("HS"):
        print(f"{YELLOW}[!] WARNING: Using {alg}. Symmetric keys are weaker than RS256.{RESET}")

def check_exp(payload):
    now = int(time.time())
    exp = payload.get("exp")
    if exp and exp < now:
        print(f"{RED}[!] VULNERABILITY: Token is expired!{RESET}")
    else:
        print(f"{GREEN}[+] Token is not expired.{RESET}")

def check_iat(payload):
    if "iat" not in payload:
        print(f"{YELLOW}[!] WARNING: No 'iat' claim.{RESET}")

def check_missing_claims(payload):
    for c in ("iss", "aud"):
        if c not in payload:
            print(f"{YELLOW}[!] WARNING: Missing claim '{c}'{RESET}")

def print_summary(header, payload, signature_valid):
    print(f"\n{BOLD}==== JWT Security Assessment ===={RESET}")
    print(f"Algorithm: {header.get('alg', 'unknown')}")

    if signature_valid:
        print(f"Signature: {GREEN}VALID{RESET}")
    else:
        print(f"Signature: {RED}INVALID{RESET}")

    exp = payload.get("exp", 0)
    now = int(time.time())
    expired = exp and exp < now

    if expired:
        print(f"Token Status: {RED}EXPIRED{RESET}")
    else:
        print(f"Token Status: {GREEN}VALID (not expired){RESET}")

    missing = [c for c in ("iss", "aud") if c not in payload]
    if missing:
        print(f"Missing Claims: {', '.join(missing)}")
    else:
        print("Missing Claims: None")

    if not signature_valid or expired or missing:
        print(f"Overall Risk: {RED}HIGH{RESET}")
    else:
        print(f"Overall Risk: {GREEN}LOW{RESET}")

    print(f"{BOLD}================================{RESET}")


def analyze_jwt(header, payload, signature_valid):
    print(f"\n{CYAN}=== Security Analysis ==={RESET}")
    check_alg_none(header)
    check_weak_alg(header)
    check_exp(payload)
    check_iat(payload)
    check_missing_claims(payload)
    print_summary(header, payload, signature_valid)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="JWT Security Analyzer — decodes, verifies, and checks for common vulnerabilities."
    )

    parser.add_argument("--token", "-t", required=True)
    parser.add_argument("--secret", "-s", default="")
    args = parser.parse_args()

    try:
        header, payload, signature, h_b64, p_b64, s_b64 = decode_jwt(args.token)
    except Exception as e:
        print(f"{RED}[X] Failed to decode token:{RESET}", e)
        exit(1)

    print(f"\nHEADER: {header}")
    print(f"PAYLOAD: {payload}")

    alg = header.get("alg", "")

    if alg.startswith("HS"):
        signature_valid = verify_signature(h_b64, p_b64, s_b64, args.secret, alg)
        color = GREEN if signature_valid else RED
        print(f"SIGNATURE VALID? {color}{signature_valid}{RESET}")
    else:
        print(f"{YELLOW}Signature verification skipped for non-HMAC algorithm: {alg}{RESET}")
        signature_valid = False

    analyze_jwt(header, payload, signature_valid)
