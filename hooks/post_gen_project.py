"""This module is called after project is created."""

import textwrap
from pathlib import Path
from typing import Final

# Get the root project directory:
PROJECT_DIRECTORY = Path.cwd().resolve(strict=True)
PROJECT_NAME: Final = "{{ cookiecutter.project_name }}"


def print_further_instructions() -> None:
    """Shows user what to do next after project creation."""
    message = f"""
    Your project {PROJECT_NAME} is created.
    Now you can start working on it:

        cd {PROJECT_NAME}
    """
    print(textwrap.dedent(message))  # noqa: T201


print_further_instructions()
