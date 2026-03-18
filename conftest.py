import pytest
from datetime import datetime


def pytest_configure(config):

    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    report_name = f"reports/report_{now}.html"

    config.option.htmlpath = report_name