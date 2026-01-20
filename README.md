# RoBee

RoBee is Bee King's automated beehive stewardship platform.

## Quick start (local)
```bash
cd ~/Documents/GitHub/RoBee
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn
uvicorn apps.api.main:app --host 0.0.0.0 --port 8080

Open:

http://localhost:8080/

http://localhost:8080/api/health



Open:

http://localhost:8080/

http://localhost:8080/api/health

