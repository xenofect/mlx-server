import sys

from mlx_lm import server


def main() -> None:
    # Default arguments you want to always use
    default_args = [
        "--model",
        "mlx-community/Qwen2.5-Coder-32B-Instruct-4bit",
        "--host",
        "127.0.0.1",
        "--port",
        "8080",
        "--trust-remote-code",  # if needed
    ]

    # Combine with any extra arguments passed by the user
    sys.argv = ["mlx_lm.server", *default_args, *sys.argv[1:]]

    # Run the actual server
    server.main()
