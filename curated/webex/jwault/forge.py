import jwt
import time

secret = "679701384e6fbf43dd21db0c21d3a183866af139417de85255a7ec46ba012afd"
opens_at = 1797159840

payload = {
    "sub": "admin",
    "iat": int(time.time()),
    "exp": opens_at + 10000,  # comfortably past opens_at
}

token = jwt.encode(payload, secret, algorithm="HS256")
print(token)