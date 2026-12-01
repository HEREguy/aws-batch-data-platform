output "raw_bucket_name" {
  description = "The S3 bucket name for raw data"
  value       = aws_s3_bucket.raw.id
}

output "curated_bucket_name" {
  description = "The S3 bucket name for curated data"
  value       = aws_s3_bucket.curated.id
}

output "glue_database_name" {
  description = "The Glue Data Catalog database name"
  value       = aws_glue_catalog_database.default.name
}

output "athena_workgroup_name" {
  description = "The Athena workgroup name"
  value       = aws_athena_workgroup.default.name
}