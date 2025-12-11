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

#### Example:

```
python3 OAuth_JWT_Token_Security_Analyzer.py \
    --token "xxx.yyy.zzz" \
    --secret "my_secret_key"
```

---

#### What the tool does:

* Decodes the header + payload
* Verifies the HMAC signature (HS256 / HS384 / HS512)
* Checks expiry, missing claims, weak algorithms, etc.
* Prints a small summary at the end
