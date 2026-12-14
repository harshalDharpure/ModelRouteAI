"""Compatibility entry point for the experimental local gateway."""
from inference_gateway.api import Handler, main
from inference_gateway.providers import forward
from inference_gateway.validation import validate

if __name__ == "__main__":
    main()
