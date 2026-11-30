def write_report(directory, name, text):
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / name
    destination.write_text(text, encoding="utf-8")
    return destination
