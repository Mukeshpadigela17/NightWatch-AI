"""Integration boundary; use official Tirion/Omega docs and credentials."""
import os

def integration_status():
    return {"tirion_key_present": bool(os.getenv("TIRION_API_KEY")),
            "omega_key_present": bool(os.getenv("OMEGA_API_KEY")),
            "note": "Environment variables do not prove a working integration."}

def tirion_build(project_path="."):
    raise NotImplementedError("Connect the official Tirion SDK/API here.")

def omega_run(agent_name, payload):
    raise NotImplementedError("Connect the official Omega SDK/API here.")
