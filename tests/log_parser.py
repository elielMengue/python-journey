import unittest
from analyzer.log_parser import parser

class TestLogParser(unittest.TestCase):
    def test_parser(self):
        testcase = "ERROR   2026-01-13 08:15:22 Database-Module Connection timeout: unable to reach postgres-db-01"
        expected = parser(testcase)

        self.assertIsInstance(expected, list)


