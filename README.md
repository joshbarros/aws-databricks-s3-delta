# aws-databricks-s3-delta

**AWS × Databricks**: read a Parquet file from an **S3** lake into a **Delta Lake** bronze table
on Databricks, then aggregate. Completes the AWS + Databricks + Snowflake triangle.

## What it proves
- **Cross-cloud**: Databricks (Delta/Spark) reading directly from **AWS S3**
- **Bronze layer** of a medallion fed from the cloud object store
- Correct **access model**: Unity Catalog **storage credential + external location** (production),
  or a cluster **instance profile / secret-scope** for `fs.s3a`

## Important constraint (honest)
Databricks **Free Edition uses serverless compute**, which does **not** allow arbitrary
`fs.s3a` credentials and cannot read `s3://` without a **Unity Catalog external location**
(created with account-admin). Classic clusters aren't available on Free Edition.
So this notebook is written to run unchanged on a **UC-enabled workspace** (with an external
location for the bucket) or a **classic cluster** with an instance profile / secret scope.

## Same data, proven elsewhere
The exact S3 object used here (`s3://<lake-bucket>/snowflake/repos.parquet`, **217 rows**) was
already loaded live into:
- **AWS Athena** (`aws-lake-athena`, partitioned Parquet) — 217 rows
- **Snowflake** (`aws-snowflake-integration`, `COPY INTO`) — 217 rows

This notebook is the Databricks leg (S3 → Delta bronze), pending a UC external location.

## Run
1. Create a storage credential + external location for the bucket (Account console), **or** on a
   classic cluster attach an instance profile / set `fs.s3a` via a secret scope.
2. Import `notebook/s3_to_delta.py` and Run all.
3. It prints `BRONZE_ROWS` and shows top languages.

## Architecture
See [`ARCHITECTURE.md`](ARCHITECTURE.md).
