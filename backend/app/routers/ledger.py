from fastapi import APIRouter
import hashlib
import time
import json

router = APIRouter()
CHAIN: list[dict] = []

def hash_block(b: dict) -> str:
    return hashlib.sha256(json.dumps(b, sort_keys=True).encode()).hexdigest()

@router.post("/append")
async def append(payload: dict):
    prev_hash = CHAIN[-1]["hash"] if CHAIN else "0" * 64
    block = {
        "index": len(CHAIN),
        "prev_hash": prev_hash,
        "timestamp": int(time.time()),
        "payload": payload
    }
    block["hash"] = hash_block(block)
    CHAIN.append(block)
    return block

@router.get("/blocks")
async def blocks():
    return CHAIN

@router.get("/evidence/{evidence_id}")
async def get_evidence(evidence_id: str):
    return {"evidence_id": evidence_id, "status": "generated"}
