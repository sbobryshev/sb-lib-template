import re
import sys
from typing import Final

MODULE_REGEX: Final = r"^[a-z][a-z0-9\-]*[a-z0-9]$"
MODULE_NAME: Final = "{{ cookiecutter.project_name }}"


def _validate_project_name() -> None:
    """
    This validator is used to ensure that `project_name` is valid.
    """
    if not re.match(MODULE_REGEX, MODULE_NAME):
        message = [
            "ERROR: The project slug {0} is not a valid Python module name.",
            "Followed by any lowercase letters, numbers or hyphens (-).",
            "End with a lowercase letter or number.",
        ]
        if "_" in MODULE_NAME:
            message.append("Do not use underscores (_) in your project name.")
        raise ValueError(" ".join(message).format(MODULE_NAME))


validators = (_validate_project_name,)

for validator in validators:
    try:
        validator()
    except ValueError as ex:
        print(ex)  # noqa: T201
        sys.exit(1)
