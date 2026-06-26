import dlt

@dlt.table 

def transform_raw():
  return spark.range(10)


