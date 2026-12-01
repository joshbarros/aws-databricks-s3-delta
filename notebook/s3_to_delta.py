# Databricks notebook source
# MAGIC %md
# MAGIC # AWS S3 -> Delta Lake (Bronze) on Databricks
# MAGIC Reads a Parquet file from an **AWS S3** lake into a **Delta** table (bronze layer),
# MAGIC then aggregates it. This is the AWS x Databricks leg of the multi-cloud pipeline.
# MAGIC
# MAGIC Access model:
# MAGIC - Production / Unity Catalog: a **storage credential + external location** for the bucket
# MAGIC   (Databricks Free Edition serverless requires this; needs account admin to create).
# MAGIC - Classic cluster: an **instance profile** (or `fs.s3a.access.key/secret.key` via a secret scope).
# MAGIC   (Do NOT hardcode keys; use a secret scope.)

# COMMAND ----------

BUCKET = "<your-lake-bucket>"  # e.g. portfolio-aws-<account>-lake
PATH = f"s3a://{BUCKET}/snowflake/repos.parquet"

# If using a secret scope (classic cluster), uncomment:
# spark.conf.set("fs.s3a.access.key", dbutils.secrets.get(scope="aws", key="access_key"))
# spark.conf.set("fs.s3a.secret.key", dbutils.secrets.get(scope="aws", key="secret_key"))

# COMMAND ----------

df = spark.read.parquet(PATH)
df.write.format("delta").mode("overwrite").saveAsTable("workspace.portfolio.bronze_repos_from_s3")
print("BRONZE_ROWS", spark.table("workspace.portfolio.bronze_repos_from_s3").count())

# COMMAND ----------

display(spark.sql("""
    select language, count(*) as repos, sum(stars) as stars
    from workspace.portfolio.bronze_repos_from_s3
    group by language order by repos desc limit 6
"""))
