"""Unit tests for v2 semantic YAML metric type params.

`fill_nulls_with` is part of the v2 metric YAML and of MetricTypeParams, so it
must be copied over when a metric is parsed. Otherwise the semantic manifest
drops it and MetricFlow cannot fill empty slices.
"""

from typing import Any, Dict

from dbt.artifacts.resources import MetricTypeParams
from dbt.contracts.graph.unparsed import UnparsedMetricV2
from dbt.parser.schema_yaml_readers import MetricParser


def _metric_type_params(data: Dict[str, Any]) -> MetricTypeParams:
    unparsed = UnparsedMetricV2.from_dict(data)
    # The helpers used for a simple metric do not read any parser state.
    parser = MetricParser.__new__(MetricParser)
    return parser._get_metric_type_params(unparsed, generated_from="semantic_model.test.orders")


def test_v2_simple_metric_fill_nulls_with_reaches_type_params():
    type_params = _metric_type_params(
        {
            "name": "orders_count",
            "type": "simple",
            "agg": "count",
            "expr": 1,
            "fill_nulls_with": 0,
        }
    )

    assert type_params.fill_nulls_with == 0


def test_v2_metric_without_fill_nulls_with_stays_none():
    type_params = _metric_type_params(
        {
            "name": "orders_count",
            "type": "simple",
            "agg": "count",
        }
    )

    assert type_params.fill_nulls_with is None
