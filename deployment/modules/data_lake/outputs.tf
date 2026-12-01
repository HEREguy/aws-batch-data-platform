output "bucket_name" {
  description = "The S3 bucket name for this environment"
  value       = aws_s3_bucket.data_lake.id
}

output "raw_prefix" {
  description = "Prefix for raw data within the bucket"
  value       = var.raw_prefix
}

output "curated_prefix" {
  description = "Prefix for curated data within the bucket"
  value       = var.curated_prefix
}

output "glue_database_name" {
  description = "The Glue Data Catalog database name"
  value       = aws_glue_catalog_database.default.name
}

output "athena_workgroup_name" {
  description = "The Athena workgroup name"
  value       = aws_athena_workgroup.default.name
}