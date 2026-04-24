"""
Copyright (c) Microsoft Corporation.
Licensed under the MIT license.
"""

from common.apiclientresults import ExecuteNotebookResult
from common.testresult import TestResults
import logging


class ExecutionResultsValidator(object):
    def validate(self, results):
        pass

    def _validate_result(self, result):
        pass

    def _validate_test_results(self, exit_output):
        pass


class TestCaseFailureException(Exception):
    def __init__(self, message):
        super().__init__(message)


class JobExecutionFailureException(Exception):
    def __init__(self, message):
        super().__init__(message)


class NotebookExecutionFailureException(Exception):
    def __init__(self, message):
        super().__init__(message)


class InvalidNotebookOutputException(Exception):
    def __init__(self, message):
        super().__init__(message)
