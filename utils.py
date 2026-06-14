def slugify(text):
    """Convert text to a URL-safe slug."""
    return "-".join(text.lower().split())

def word_count(text):
    """Return the number of words in text."""
    return len(text.split())

def format_output(text, verbose=False):
    return text.upper() if verbose else text