set -e

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Running pytest..."
pytest -v -s -m "regression and sanity" test_cases/TestAdminLogin.py --html ./reports/reports.html

echo ""
echo "Test execution finished."

