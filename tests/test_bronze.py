import pytest
from databricks.connect import DatabricksSession
from pyspark.testing.utils import assertDataFrameEqual, assertSchemaEqual 
from pyspark.sql.types import StructType, StructField, StringType, IntegerType
import sys
import os

sys.path.append('./src')

#Spark connection is under conftest.py

def test_row_count(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    assert df.count() >= 10

def test_row_count1(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    assert df.count() >= 100000
    
def test_column_order(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    expected_columns = [
        "MODELYEAR", "MAKE", "MODEL", "VEHICLECLASS", "ENGINESIZE", "CYLINDERS",
        "TRANSMISSION", "FUELTYPE", "FUELCONSUMPTION_CITY", "FUELCONSUMPTION_HWY",
        "FUELCONSUMPTION_COMB", "FUELCONSUMPTION_COMB_MPG", "CO2EMISSIONS"
    ]
    assert df.columns == expected_columns

def test_column_datatypes(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    expected_types = {
        "MODELYEAR": "bigint",
        "MAKE": "string",
        "MODEL": "string",
        "VEHICLECLASS": "string",
        "ENGINESIZE": "double",
        "CYLINDERS": "bigint",
        "TRANSMISSION": "string",
        "FUELTYPE": "string",
        "FUELCONSUMPTION_CITY": "double",
        "FUELCONSUMPTION_HWY": "double",
        "FUELCONSUMPTION_COMB": "double",
        "FUELCONSUMPTION_COMB_MPG": "bigint",
        "CO2EMISSIONS": "bigint"
    }
    schema = dict((f.name, f.dataType.simpleString()) for f in df.schema.fields)
    assert schema == expected_types
    
def test_non_empty_columns(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    assert all(col in df.columns for col in ["MAKE", "MODEL", "CO2EMISSIONS"])

def test_no_null_make(spark):
    df = spark.read.table("gannychan.rawdata.fuelconsumptionco2")
    assert df.filter(df.MAKE.isNull()).count() == 0

def test_using_fixture_csv(load_fixture):
    data = load_fixture("products-100.csv")
    assert data.count() >= 5
    
def test_using_fixture_json(load_fixture):
    data = load_fixture("product.json")
    assert data.count() >= 5