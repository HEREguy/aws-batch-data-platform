variable "region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "bucket_name" {
  description = "S3 bucket name for production (raw and curated stored as prefixes)"
  type        = string
}

variable "glue_database_name" {
  description = "Glue Data Catalog database name (production)"
  type        = string
}

variable "athena_workgroup_name" {
  description = "Athena workgroup name (production)"
  type        = string
}

variable "tags" {
  description = "Tags to apply to all resources"
  type        = map(string)
  default     = {}
}