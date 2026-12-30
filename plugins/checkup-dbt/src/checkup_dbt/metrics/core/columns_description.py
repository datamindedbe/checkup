from typing import ClassVar

from checkup_dbt.manifest_query import (
    column_has_description,
    column_without_description,
)
from checkup_dbt.metrics.base import CountTarget, DbtCountMetric, DbtDiagnosticMetric


class DbtColumnsWithDescriptionMetric(DbtCountMetric):
    name: str = "dbt_columns_with_description"
    description: str = "Number of columns with descriptions"
    unit: str = "columns"
    count_target: ClassVar[CountTarget] = CountTarget.COLUMNS
    predicate = column_has_description
    log_message: ClassVar[str] = "Found {value} columns with descriptions"


class DbtColumnsWithoutDescriptionMetric(DbtDiagnosticMetric):
    name: str = "dbt_columns_without_description"
    description: str = "Number of columns without descriptions"
    unit: str = "columns"
    count_target: ClassVar[CountTarget] = CountTarget.COLUMNS
    predicate = column_without_description
    diagnostic_prefix: ClassVar[str] = "Columns without description"
    log_message: ClassVar[str] = "Found {value} columns without descriptions"
