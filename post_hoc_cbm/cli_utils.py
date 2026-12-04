import argparse


def str2bool(value):
    """Parse a boolean command-line value.

    argparse's ``type=bool`` treats every non-empty string (including "False") as True,
    so boolean options use this parser instead. Passing the option without a value
    (``--flag``) also means True when the option is declared with ``nargs="?", const=True``.
    """
    if isinstance(value, bool):
        return value
    if value.lower() in ("yes", "true", "t", "y", "1"):
        return True
    if value.lower() in ("no", "false", "f", "n", "0"):
        return False
    raise argparse.ArgumentTypeError("Boolean value expected (True/False).")
