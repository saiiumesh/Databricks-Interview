import dlt

# setting expectation through rules

rules = {
    "OrderID": "OrderID IS NOT NULL",
    "Quantity": "Quantity > 0",
    "Price": "Price >= 0"
}


@dlt.table(name="inc_table")

@dlt.expect_all_or_fail(rules)

def inc_table():
    df = spark.readStream.format("cloudFiles").option("cloudFiles.format", "csv") \
        .load("/Volumes/databricks_interview/source/source_orders")
    return df