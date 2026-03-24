import hashlib
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(title="Feature Flag Service")

flags: dict[str, dict[str, int | bool]] = {}


class FlagPayload(BaseModel):
    enabled: bool
    rollout_percentage: int = Field(ge=0, le=100)


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "feature-flag-service", "status": "ok"}


@app.post("/flags")
def upsert_flag(flag_key: str, payload: FlagPayload) -> dict[str, str]:
    flags[flag_key] = {
        "enabled": payload.enabled,
        "rollout_percentage": payload.rollout_percentage,
    }
    return {"message": "flag upserted", "flag_key": flag_key}


@app.get("/flags")
def list_flags() -> dict[str, dict[str, int | bool]]:
    return flags


def _bucket(user_id: str, flag_key: str) -> int:
    digest = hashlib.sha256(f"{user_id}:{flag_key}".encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % 100


@app.get("/flags/{flag_key}/evaluate")
def evaluate(flag_key: str, user_id: str = Query(min_length=1)) -> dict[str, bool | int]:
    flag = flags.get(flag_key)
    if not flag:
        raise HTTPException(status_code=404, detail="flag not found")
    if not flag["enabled"]:
        return {"enabled": False, "bucket": -1}
    bucket = _bucket(user_id, flag_key)
    enabled_for_user = bucket < int(flag["rollout_percentage"])
    return {"enabled": enabled_for_user, "bucket": bucket}
