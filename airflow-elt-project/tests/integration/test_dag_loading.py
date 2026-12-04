"""Integration tests for DAG loading and task execution."""

import platform

import pytest

# Airflow does not support native Windows, and its test DB setup fails on macOS here.
# These tests run on Linux (CI, WSL2, or Docker).
pytestmark = pytest.mark.skipif(
    platform.system() in {"Windows", "Darwin"},
    reason="Airflow DAG tests run on Linux only (unsupported on Windows/macOS)",
)


class TestDAGLoading:
    """Tests that all DAGs load without errors."""

    def test_dag_bag_loads_without_errors(self, dag_bag):
        """Test that DagBag loads without import errors."""
        assert len(dag_bag.import_errors) == 0, f"DAG import errors: {dag_bag.import_errors}"

    def test_usgs_earthquake_pipeline_dag_exists(self, dag_bag):
        """Test that the sample ELT pipeline DAG exists."""
        dag_id = "usgs_earthquake_pipeline"
        assert dag_id in dag_bag.dags, f"DAG {dag_id} not found in DagBag"

    def test_dag_has_correct_schedule(self, dag_bag):
        """Test that the DAG has the correct schedule."""
        dag = dag_bag.get_dag("usgs_earthquake_pipeline")
        assert dag.schedule_interval == "@daily"

    def test_dag_has_catchup_false(self, dag_bag):
        """Test that catchup is disabled."""
        dag = dag_bag.get_dag("usgs_earthquake_pipeline")
        assert dag.catchup is False

    def test_dag_has_max_active_runs(self, dag_bag):
        """Test that max_active_runs is set."""
        dag = dag_bag.get_dag("usgs_earthquake_pipeline")
        assert dag.max_active_runs == 1

    def test_dag_has_tags(self, dag_bag):
        """Test that DAG has expected tags."""
        dag = dag_bag.get_dag("usgs_earthquake_pipeline")
        expected_tags = {"elt", "portfolio", "aws"}
        assert expected_tags.issubset(set(dag.tags))


class TestDAGStructure:
    """Tests for DAG task structure."""

    def test_dag_has_extract_task(self, dag_bag):
        """Test that DAG has an extract task."""
        # Will be implemented when DAG is created
        # assert "extract_data" in task_ids

    def test_dag_has_load_task(self, dag_bag):
        """Test that DAG has a load task."""
        # assert "load_to_s3" in task_ids

    def test_dag_has_transform_task(self, dag_bag):
        """Test that DAG has a transform task."""
        # assert "transform_with_dbt" in task_ids

    def test_dag_has_data_quality_task(self, dag_bag):
        """Test that DAG has a data quality task."""
        # assert "data_quality_checks" in task_ids


class TestTaskDependencies:
    """Tests for task dependencies (will be implemented when DAG exists)."""

    def test_extract_before_load(self, dag_bag):
        """Test that extract runs before load."""
        # dag = dag_bag.get_dag("usgs_earthquake_pipeline")
        # extract = dag.get_task("extract_data")
        # load = dag.get_task("load_to_s3")
        # assert load in extract.downstream_list
        pass

    def test_load_before_transform(self, dag_bag):
        """Test that load runs before transform."""
        pass

    def test_transform_before_data_quality(self, dag_bag):
        """Test that transform runs before data quality."""
        pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
