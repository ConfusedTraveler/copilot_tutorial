import re

EMAIL_REGEX = re.compile(
    r"^(?!\.)"
    r"(?!.*\.\.)"
    r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"
    r"(?:\.[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
    r"@"
    r"(?:(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)\.)+"
    r"[A-Za-z]{2,63}$"
)


def _split_emails(email_input):
    if isinstance(email_input, (list, tuple, set)):
        cleaned = []
        for item in email_input:
            if item is None:
                continue
            text = str(item).strip()
            if text:
                cleaned.append(text)
        return cleaned

    if email_input is None:
        return []

    email_input = str(email_input).strip()
    if not email_input:
        return []

    parts = re.split(r"[\s,;]+", email_input)
    return [part for part in (p.strip() for p in parts) if part]


def validate_email(email_input):
    """
    Validate one or more email addresses using a regular expression.

    Args:
        email_input (str | list | tuple | set): One email or multiple emails.
            Multiple emails can be separated by commas, semicolons, or whitespace.

    Returns:
        bool: True if all email addresses are valid, False otherwise.
    """
    emails = _split_emails(email_input)
    if not emails:
        return False

    return all(EMAIL_REGEX.fullmatch(email) for email in emails)