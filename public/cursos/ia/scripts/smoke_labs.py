#!/usr/bin/env python3
"""Run the CPU-capable course labs and verify the API fails closed without auth."""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
LABS = ROOT / "labs"

def run_lab(name: str, env: dict[str, str]) -> None:
    print(f"\n=== {name} ===", flush=True)
    subprocess.run([sys.executable, str(LABS / name)], cwd=LABS, env=env, check=True)

def main() -> int:
    with tempfile.TemporaryDirectory(prefix="innodit-ai-smoke-") as tmp:
        env = os.environ.copy()
        env["MLFLOW_TRACKING_URI"] = f"sqlite:///{pathlib.Path(tmp, 'mlflow.db')}"
        run_lab("ml_baseline.py", env)
        run_lab("pytorch_autograd.py", env)
        run_lab("mlflow_experiment.py", env)

        sys.path.insert(0, str(LABS))
        from fastapi.testclient import TestClient
        from fastapi_service import app

        response = TestClient(app).post("/v1/answer", json={"question": "Explica RAG"})
        if response.status_code != 501:
            raise AssertionError(
                f"API must fail closed until authentication is integrated; got {response.status_code}"
            )
        print("PASS: API blocks unauthenticated requests (501).", flush=True)

    print("PASS: CPU labs executed successfully.", flush=True)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
