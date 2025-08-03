from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi.middleware.cors import CORSMiddleware # Pastikan ini ada

app = FastAPI()

# --- BAGIAN PENTING UNTUK CORS ---
# Untuk development, izinkan semua origin.
# DI PRODUCTION, GANTI DENGAN ORIGIN SPESIFIK FRONTEND ANDA!
origins = ["*"] # Izinkan semua origin.

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True, # Mengizinkan credentials (seperti cookies, authorization headers)
    allow_methods=["*"],    # Mengizinkan semua metode HTTP (GET, POST, PUT, DELETE, OPTIONS, dll.)
    allow_headers=["*"],    # Mengizinkan semua header
)
# --- AKHIR BAGIAN PENTING UNTUK CORS ---
# --- TAMBAHAN KODE UNTUK HELLO WORLD ---
@app.get("/")
def read_root():
    return {"message": "Hello World!"}

@app.get("/hello")
def say_hello():
    return {"message": "Hello from FastAPI!"}
# --- AKHIR TAMBAHAN KODE ---

# Dummy user database
fake_users_db = {
    "alice": {
        "username": "alice",
        "password": "secret",
    },
    "anton": {
        "username": "anton",
        "password": "hunter2",
    },
    "cipete": {
        "username": "cipete",
        "password": "raya",
    }
}

# JWT settings
SECRET_KEY = "secretkeyforjwtdemopurposes"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

def create_access_token(data: dict, expires_delta: timedelta):
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_users_db.get(form_data.username)
    if not user or user["password"] != form_data.password:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    access_token = create_access_token(data={"sub": user["username"]}, expires_delta=timedelta(minutes=30))
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/secure")
def protected_route(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=403)
        return {"message": f"Hello, {username}. You have access!"}
    except JWTError:
        raise HTTPException(status_code=403, detail="Token is invalid or expired")