import unittest
from smtplib import SMTPException
from unittest.mock import Mock

from notifications import send_notice


class NoticeTestsWithoutMock(unittest.TestCase):
    def test_sends_expected_message(self):
        class RecordingMailer:
            def __init__(self):
                self.messages = []

            def send(self, message):
                self.messages.append(message)

        mailer = RecordingMailer()

        send_notice("reader@example.test", "Ready", "Your report is ready.", mailer)

        self.assertEqual(len(mailer.messages), 1)
        message = mailer.messages[0]
        self.assertEqual(message["From"], "reports@example.test")
        self.assertEqual(message["To"], "reader@example.test")
        self.assertEqual(message["Subject"], "Ready")
        self.assertEqual(message.get_content(), "Your report is ready.\n")

    def test_propagates_send_failure(self):
        class FailingMailer:
            def __init__(self, failure):
                self.failure = failure
                self.send_count = 0

            def send(self, message):
                self.send_count += 1
                raise self.failure

        failure = SMTPException("server rejected message")
        mailer = FailingMailer(failure)

        with self.assertRaises(SMTPException) as caught:
            send_notice("reader@example.test", "Ready", "Report", mailer)

        self.assertIs(caught.exception, failure)
        self.assertEqual(mailer.send_count, 1)


class NoticeTests(unittest.TestCase):
    def setUp(self):
        self.mailer = Mock()

    def test_sends_expected_message(self):
        send_notice(
            "reader@example.test", "Ready", "Your report is ready.", self.mailer
        )

        self.mailer.send.assert_called_once()
        message = self.mailer.send.call_args.args[0]
        self.assertEqual(message["From"], "reports@example.test")
        self.assertEqual(message["To"], "reader@example.test")
        self.assertEqual(message["Subject"], "Ready")
        self.assertEqual(message.get_content(), "Your report is ready.\n")

    def test_propagates_send_failure(self):
        failure = SMTPException("server rejected message")
        self.mailer.send.side_effect = failure

        with self.assertRaises(SMTPException) as caught:
            send_notice("reader@example.test", "Ready", "Report", self.mailer)

        self.assertIs(caught.exception, failure)
        self.mailer.send.assert_called_once()


if __name__ == "__main__":
    unittest.main()
