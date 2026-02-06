import pytest
from src.cceval.main import TestClassDemoInstance

t = TestClassDemoInstance()
assert t.test_one() == 1
