"""
Copyright (c) Microsoft Corporation.
Licensed under the MIT license.
"""

import fire
import logging
import os
import datetime

import common.api as api
from common.apiclient import DEFAULT_POLL_WAIT_TIME, InvalidConfigurationException

import common.resultsview as view
from .eventhandlers import ConsoleEventHandler
from .resultsvalidator import ExecutionResultsValidator
from .reportsman import ReportWriters
from . import reportsman as reports

__version__ = '0.1.35'

BUILD_NUMBER_ENV_VAR = 'NUTTER_BUILD_NUMBER'


def get_cli_version():
    pass


def get_cli_header():
    pass


class NutterCLI(object):

    def __init__(self, debug=False, log_to_file=False, version=False):
        self._logger = logging.getLogger('NutterCLI')
        self._handle_show_version(version)

        # CLI only logger so the output is not dictated
        # by the logging configuration of all the other components
        self._set_debugging(debug, log_to_file)
        self._print_cli_header()
        self._set_nutter(debug)
        super().__init__()

    def run(self, test_pattern, cluster_id,
            timeout=120, junit_report=False,
            tags_report=False, max_parallel_tests=1,
            recursive=False, poll_wait_time=DEFAULT_POLL_WAIT_TIME, notebook_params=None):
        pass

    def list(self, path, recursive=False):
        pass

    def _handle_results(self, results, junit_report, tags_report):
        pass

    def _get_report_writer_manager(self, junit_report, tags_report):
        pass

    def _handle_reports(self, report_manager, exec_results):
        pass

    def _display_list_results(self, results):
        pass

    def _display_test_results(self, results):
        pass

    def _is_a_test_pattern(self, pattern):
        pass

    def _print_cli_header(self):
        pass

    def _set_nutter(self, debug):
        pass

    def _handle_show_version(self, version):
        pass

    def _get_version_label(self):
        pass

    def _print_config_error_and_exit(self):
        pass

    def _set_debugging(self, debug, log_to_file):
        pass


def main():
    fire.Fire(NutterCLI)


if __name__ == '__main__':
    main()
