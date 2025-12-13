import jwt
import time

payload = {
    "name": "kunai",
    "iss": "test-issuer",
    "aud": "test-audience",
    "iat": int(time.time()),
    "exp": int(time.time()) + 3600
}

secret = "my_testing_secret_123444"

print("\nChoose signing algorithm:")
print("1) HS512")
print("2) HS384")
print("3) HS256")

choice = input("\nEnter choice (1(Default)/2/3): ").strip()

alg_map = {
    "1": "HS512",
    "2": "HS384",
    "3": "HS256"
}

alg = alg_map.get(choice, "HS512")   # default to HS512 if invalid input

token = jwt.encode(payload, secret, algorithm=alg)

print("\nGenerated JWT:")
print(token)
print("\nSecret Key:", secret)
print("Algorithm Used:", alg)
