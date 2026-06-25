# Run all tests
pytest

# Run with coverage report
pytest --cov=apps --cov-report=term-missing

# Run only work order tests
pytest apps/work_orders/

# Run in parallel (4 workers)
pytest -n 4
