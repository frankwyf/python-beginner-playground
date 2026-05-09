import csv


class CSVInspector:
    def __init__(self, csvfile):
        # TODO: load CSV rows and header
        pass

    def get_header(self):
        # TODO
        raise NotImplementedError

    def get_dimension(self):
        # TODO
        raise NotImplementedError

    def count_instances(self, column_heading, value):
        # TODO
        raise NotImplementedError

    def total_missing(self):
        # TODO
        raise NotImplementedError
