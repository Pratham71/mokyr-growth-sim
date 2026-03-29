import importlib


def test_app_modules_import_cleanly():
    assert importlib.import_module("src.ui") is not None
    assert importlib.import_module("app") is not None
