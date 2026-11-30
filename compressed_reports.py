import gzip


def write_compressed_report(destination, content):
    # Closing GzipFile finalizes gzip data but leaves the caller's stream open.
    with gzip.GzipFile(fileobj=destination, mode="wb", mtime=0) as archive:
        archive.write(content)


def read_compressed_report(source):
    with gzip.GzipFile(fileobj=source, mode="rb") as archive:
        return archive.read()
