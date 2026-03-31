import requests
from fastapi.security import HTTPAuthorizationCredentials,HTTPBearer
from fastapi import Depends
from jose import jwt
from fastapi.exceptions import HTTPException


KEYCLOAK_URL="http://keycloak:8080"
REALM="fastapi-realm"
ALGORITHM="RS256"


security = HTTPBearer()

def get_jwks():
    url=f"{KEYCLOAK_URL}/realms/{REALM}/protocol/openid-connect/certs"
    return requests.get(url).json()
    
    
def verify_token(credentials:HTTPAuthorizationCredentials=Depends(security)):
    token=credentials.credentials
    
    try:
        jwks = get_jwks()
        
        header = jwt.get_unverified_header(token)
        
        key = next(
            k for k in jwks["keys"]
            if k["kid"] == header["kid"] and k["alg"] == "RS256"
        )
        
        payload = jwt.decode(
            token,key,algorithms=[ALGORITHM],options={"verify_aud":False}
        )
        
        return payload
    
    except:
        raise HTTPException(status_code=401,detail="Invalid token")