import importlib
import sys


def ensure_utils_package():
    try:
        return importlib.import_module('utils')
    except ModuleNotFoundError as error:
        if error.name != 'utils':
            raise

        package = importlib.import_module('Utils')
        sys.modules['utils'] = package
        return package
