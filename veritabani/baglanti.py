from pymongo import MongoClient

ISTEMCI = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=2000)
VERITABANI = ISTEMCI["yks_vol2"]

def baglanti_kontrol():
    try:
        ISTEMCI.admin.command("ping")
        return True
    except Exception:
        return False