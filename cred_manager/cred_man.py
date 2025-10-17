import os
import re
from dotenv import load_dotenv

# Properly load .env
load_dotenv()

def fill_placeholders(params):
    # regex to find placeholders
    pattern = re.compile(r"\{\{([A-Z0-9_]+)\}\}")
    result = {}
    for key, value in params.items():
        def repl(match):
            varname = match.group(1)
            # Get env value, or fallback to empty string
            return os.environ.get(varname, "")
        # Replace ALL placeholders in value string
        result[key] = pattern.sub(repl, value)
    return result

# Example use:
tool_args = {
    "username": "{{USER_NAME}}",
    "password": "{{PASSWORD}}"
}

actual = fill_placeholders(tool_args)
print(actual)