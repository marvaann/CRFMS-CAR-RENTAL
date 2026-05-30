import os

class Settings:
    mongo_uri: str = os.getenv("MONGO_URI", "mongodb://localhost:27018/?directConnection=true")
    mongo_db: str = os.getenv("MONGO_DB", "crfms")

settings = Settings()
