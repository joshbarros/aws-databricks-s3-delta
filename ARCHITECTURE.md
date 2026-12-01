# Architecture

```mermaid
flowchart LR
    S3[(AWS S3<br/>s3://bucket/snowflake/repos.parquet)] -->|external location / instance profile| SPK[Databricks Spark<br/>spark.read.parquet s3a]
    SPK --> B[(Delta bronze<br/>workspace.portfolio.bronze_repos_from_s3)]
    B --> GOLD[SQL: language aggregates]
    GOLD --> BI[Databricks SQL / dashboards]
```

## Access model
- **Unity Catalog (serverless)**: `storage credential` (IAM role + trust) + `external location`.
  Required on Free Edition to read `s3://`; creating these needs account admin.
- **Classic cluster**: instance profile or `fs.s3a.access.key`/`fs.s3a.secret.key` from a secret scope.

## Triangle
Same S3 Parquet object feeds three engines:
- AWS **Athena** (external table, partition pruning)
- **Snowflake** (external stage + `COPY INTO`)
- **Databricks** (Spark `s3a` -> Delta bronze)  ← this project
