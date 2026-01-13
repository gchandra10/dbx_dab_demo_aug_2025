## Spark Session

https://docs.databricks.com/aws/en/dev-tools/databricks-connect/python/tutorial-serverless

Remember to add the following in ~/.databrickscfg PROFILE
**serverless_compute_id = auto** 

```
databricks auth login --profile DEFAULT
```

```
uv add "pytest"
uv add "databricks-connect==17.3.*" 
uv add "pytest-html"
uv add "pytest-xdist"

```
17.3 with Python 13.3 works well and can use serverless.

```
.venv/bin/activate
```

## PyTest

```
uv run pytest . -v
```
To run test in distributed mode (if there are more than 50 tests)
else overhead of starting cores will be more.

-n auto (dont use it in CICD)

```
uv run pytest . -v  -n 4
```

Run pytest in loop

```
uv run pytest -f
```

HTML Report

```
uv run pytest --html==report.html
```

## Bundle
```
https://docs.databricks.com/en/dev-tools/bundles/settings.html#bundle-mappings

databricks bundle validate

databricks bundle deploy -t dev

databricks bundle run dbx_dab_demo_aug_2025_pipeline

databricks bundle destroy



```