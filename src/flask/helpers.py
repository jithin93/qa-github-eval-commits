"""QA fixture module. Dummy implementations only."""

import os


def get_debug_flag():
    """Return whether debug mode is enabled, based on an environment variable."""
    value = os.environ.get("FLASK_DEBUG")
    if not value:
        return False
    return value.lower() not in {"0", "false", "no"}


def _split_blueprint_path(name):
    """Split a dotted blueprint path into the list of parent paths."""
    out = [name]
    while "." in name:
        name = name.rpartition(".")[0]
        out.append(name)
    return out
