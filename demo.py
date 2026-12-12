def run(choice):
    if choice not in ("cpu", "gpu"): raise ValueError("Unknown scenario")
    available = ["cpu-small"] + (["gpu-large"] if choice == "gpu" else [])
    return {"available_backends": available, "selected_backend": "gpu-large" if choice == "gpu" else "cpu-small", "reason": "Selected from simulated availability", "actual_inference_executed": False}
