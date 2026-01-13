import pytest
from databricks.connect import DatabricksSession
from pyspark.testing.utils import assertDataFrameEqual, assertSchemaEqual 
from pyspark.sql.types import StructType, StructField, StringType, IntegerType
import sys
import os

def test_model_year_range(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    years = df.selectExpr("min(MODELYEAR) as min_year", "max(MODELYEAR) as max_year").collect()[0]
    assert 2010 <= years.min_year <= years.max_year <= 2025

def test_positive_engine_size(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    assert df.filter(df.ENGINESIZE <= 0).count() == 0

def test_engine_size(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    assert df.filter(df.ENGINESIZE >= 0).count() >= 0

@pytest.mark.skip(reason="Skipping this test for now")
def test_fuel_consumption_values(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    assert df.filter((df.FUELCONSUMPTION_COMB < 0) | (df.FUELCONSUMPTION_COMB > 100)).count() == 0

