"""Synthetic single-record editor for the supervisor handoff exercise."""


def valid_title(title):
    return bool(title.strip())


def save_title(record, title):
    record.write_text(title, encoding="utf-8")
    return valid_title(title)


def open_title(record):
    return record.read_text(encoding="utf-8")
