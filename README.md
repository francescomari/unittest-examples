# Python unittest patterns

Three small examples, each pairing code under test with tests. Everything uses
only the Python standard library.

## Resource management

[Code](file_reports.py) | [Tests](test_file_reports.py)

Create and overwrite reports in real temporary directories. `setUp` gives each
test an isolated directory; `tearDown` removes it afterward, even when the test
fails. The alternative `addCleanup` pattern registers cleanup immediately and
also runs it if later code in `setUp` fails (when `tearDown` would not run).

## In-memory files

[Code](compressed_reports.py) | [Tests](test_compressed_reports.py)

Read and write gzip data through `io.BytesIO` instead of disk files. The tests
show how to inspect bytes with `getvalue()`, rewind with `seek(0)`, and preserve
caller-owned streams. `subTest` checks several payloads independently, and
`assertRaises` checks invalid input.

## Mocks

[Code](notifications.py) | [Tests](test_notifications.py)

`SMTPMailer` wraps the SMTP connection, while `send_notice` receives a mailer
as an explicit dependency. In real use, pass `SMTPMailer("mail.example.test")`;
in tests, pass a plain `unittest.mock.Mock()` instead. No `patch()` or network
connections are needed. The tests inspect calls and message contents, and use
`side_effect` to simulate a send failure and verify that it propagates to the
caller. A plain mock creates attributes on demand; it does not validate the
real class's methods or signatures.

Compare `NoticeTests` with `NoticeTestsWithoutMock` in the same test file.
The latter defines an inner class in each test and checks the same behavior,
but implements message recording, call counting, and failures manually.
`Mock` supplies that bookkeeping and configurable behavior for you.

## Running the tests

From this directory:

```bash
python3 -m unittest -v
```

To run just one topic:

```bash
python3 -m unittest test_notifications -v
```
