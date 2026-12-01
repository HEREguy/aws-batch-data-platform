variable "environment" {
  description = "Environment name (staging or production)"
  type        = string
}

variable "region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "raw_bucket_name" {
  description = "S3 bucket name for raw data (extracted API data)"
  type        = string
}

variable "curated_bucket_name" {
  description = "S3 bucket name for curated data (Parquet, partitioned)"
  type        = string
}

variable "glue_database_name" {
  description = "Glue Data Catalog database name"
  type        = string
}

variable "athena_workgroup_name" {
  description = "Athena workgroup name"
  type        = string
}

variable "tags" {
  description = "Tags to apply to all resources"
  type        = map(string)
  default     = {}
}