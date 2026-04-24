"""
Copyright (c) Microsoft Corporation.
Licensed under the MIT license.
"""

import logging
import sys
from common.api import NutterStatusEvents
from common.statuseventhandler import EventHandler


class ConsoleEventHandler(EventHandler):
    def __init__(self, debug):
        self._debug = debug
        self._listed_tests = 0
        self._filtered_tests = 0
        self._done_tests = 0
        self._scheduled_tests = 0
        super().__init__()

    def handle(self, event_queue):
        pass

    def _get_and_handle(self, event_queue):
        pass

    def _print_output(self, output):
        pass

    def _get_output(self, event_instance):
        pass

    def _get_event_ouput(self, event_instance):
        pass

    def _handle_testlisting(self, event):
        pass

    def _handle_testlistingfiltered(self, event):
        pass

    def _handle_testlistingresults(self, event):
        pass

    def _handle_testsexecuted(self, event):
        pass

    def _handle_testsexecutionrequest(self, event):
        pass

    def _handle_testscheduling(self, event):
        pass

    def _handle_testsexecutionresult(self, event):
        pass

    def _num_of_test_to_execute(self):
        pass
