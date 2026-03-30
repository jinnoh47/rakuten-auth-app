import os

# get environment variables 
SECRET_KEY = os.getenv("SECRET_KEY", "k8x!mQ9vZ#2wP$nL7jR4tY0uA5sD3fG6h")
ALGORITHM = "HS256" #pyjwt signing algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = 30