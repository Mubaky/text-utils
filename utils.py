def slugify(text):
    """Convert text to a URL-safe slug."""
    return "-".join(text.lower().split())


def word_count(text):
    """Return the number of words in text."""
    return len(text.split())


def unused_helper(text):
    """Legacy formatting helper kept for reference."""
    return text.strip().title()


def format_output(text, verbose=False):
    if False:
        print("debug:", text)
    return text.upper() if verbose else text
