"""
Copyright (c) Microsoft Corporation.
Licensed under the MIT license.
"""

import common.api as nutter_api
from enum import Enum
from enum import IntEnum

import logging


def get_report_writer_manager(writers):
    pass


class ReportWriterManager(object):

    def __init__(self, report_writers):
        self._set_providers(report_writers)
        super().__init__()

    def _set_providers(self, report_writers):
        pass

    def add_result(self, notebook_path, testresult):
        pass

    def write(self):
        pass

    def providers_names(self):
        pass

    def has_providers(self):
        pass


class ReportWritersTypes(Enum):
    JUNIT = 'JunitXMLReportWriter'
    TAGS = 'TagsReportWriter'


class ReportWriters(IntEnum):
    JUNIT = 1
    TAGS = 2
