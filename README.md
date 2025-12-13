# OAuth-JWT-Security-Analyzer
This is a command-line tool I built while learning more about OAuth and JWT internals. It lets you decode a JWT, verify its signature (HS256 / HS384 / HS512), and run a few basic security checks—like expired tokens, missing claims, weak algorithms, etc. It doesn’t rely on any external JWT libraries; everything (decoding + HMAC verification) is done manually using Python’s standard library. Great for understanding what’s inside a token, checking signatures, and spotting common issues like expired tokens or missing claims.

## Features

- Decode JWT header & payload
- Verify HMAC signatures (HS256 / HS384 / HS512)
- Check expiry, missing claims, weak algorithms
- Simple CLI usage
- No external libraries — just pure Python

## Files in this repo
- OAuth_JWT_Token_Security_Analyzer.py → Main analyzer
- generate_token.py → one can generate Tokens to test from this script, Just do 
  `python3 generate_jwt.py`
- README.md → You’re reading it :P

## How to Run

#### **1. Generate a test token**

If you just want a token to test this script:

```
python3 generate_token.py
```
It will print a fresh JWT to your terminal.
Copy that token — we’ll use it in the next step.

---

#### **2. Analyze a JWT**

Once you have a token (either your own or one from the generator), run:

```
python3 OAuth_JWT_Token_Security_Analyzer.py --token "<JWT_HERE>" --secret "<your_secret>"
```

### **Example**

```
python3 OAuth_JWT_Token_Security_Analyzer.py --token "eyJhbGciOiJIUzUxMiIsInR5cCI6IkpXVCJ9.eyJuYW1lIjoia3VuYWkiLCJpc3MiOiJ0ZXN0LWlzc3VlciIsImF1ZCI6InRlc3QtYXVkaWVuY2UiLCJpYXQiOjE3NjU2MTgwODUsImV4cCI6MTc2NTYyMTY4NX0.sPZPCZ4nMZCoDjklXjuT1wKtfsDD__UfEgTxwKfWt75-uGzzXJoTu6wlmEAisLSX0amuu8rtdsuyvGgkJ3Ao-A" --secret my_testing_secret_123444
```
### **Example Output**
```
HEADER: {'alg': 'HS512', 'typ': 'JWT'}
PAYLOAD: {'name': 'kunai', 'iss': 'test-issuer', 'aud': 'test-audience', 'iat': 1765618085, 'exp': 1765621685}
SIGNATURE VALID? True

=== Security Analysis ===
[!] WARNING: Using HS512. Symmetric keys are weaker than RS256.
[+] Token is not expired.

==== JWT Security Assessment ====
Algorithm: HS512
Signature: VALID
Token Status: VALID (not expired)
Missing Claims: None
Overall Risk: LOW
================================
```

### **Note**

* If you mistype the token or forget to pass `--secret`, the script will still run — but the signature check will fail.
  You’ll see something like:

```
SIGNATURE VALID? False/INVALID
Overall Risk: HIGH
```

* The tool treats any invalid or unverifiable signature as **high-risk** on purpose.

---

### **Important**

When running the analyzer:

* Your **token must always be in quotes**.
* Your **secret should NOT be in quotes** unless it contains spaces.

Correct:

```
python3 OAuth_JWT_Token_Security_Analyzer.py --token "xxx.yyy.zzz" --secret my_secret_key
```

Also fine (if secret contains spaces):

```
python3 OAuth_JWT_Token_Security_Analyzer.py --token "xxx.yyy.zzz" --secret "my secret with spaces"
```

This also works:

```
--secret "my_secret"
```

…but quoting the **token** is mandatory.

---

The script uses a strict signature comparison (`hmac.compare_digest`), so even tiny mistakes (wrong secret, typo in token, copy-paste errors) will show up clearly.

If you try a token with an unsupported algorithm (e.g., RS256), the script won’t crash — it just skips signature verification and tells you.

---

#### What the tool does:

* Decodes the header + payload
* Verifies the HMAC signature (HS256 / HS384 / HS512)
* Checks expiry, missing claims, weak algorithms, etc.
* Prints a small summary at the end
