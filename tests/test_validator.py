import pandas as pd

from tinyml.validator import ColumnSchema, DataValidator


def test_schema_ok() -> None:
    schema = [
        ColumnSchema("age", "float", min_value=0, max_value=120),
        ColumnSchema("name", "str"),
    ]
    v = DataValidator(schema)
    df = pd.DataFrame({"age": [25.0, 40.0], "name": ["a", "b"]})
    result = v.validate(df)
    assert result.ok


def test_schema_fail() -> None:
    schema = [ColumnSchema("age", "float", min_value=0, max_value=100)]
    v = DataValidator(schema)
    df = pd.DataFrame({"age": [25.0, 150.0]})
    result = v.validate(df)
    assert not result.ok
    assert any("max" in e for e in result.errors)


def test_drift() -> None:
    schema = [ColumnSchema("x", "float")]
    v = DataValidator(schema)
    ref = pd.DataFrame({"x": [1.0, 2.0, 3.0]})
    cur = pd.DataFrame({"x": [10.0, 11.0, 12.0]})
    result = v.check_drift(ref, cur, threshold=0.5)
    assert not result.ok
