# S3 bucket for raw extracted data
resource "aws_s3_bucket" "raw" {
  bucket = var.raw_bucket_name

  tags = merge(
    var.tags,
    {
      Name        = "raw-${var.environment}"
      Environment = var.environment
      ManagedBy   = "terraform"
      Tier        = "raw"
    }
  )
}

resource "aws_s3_bucket_versioning" "raw" {
  bucket = aws_s3_bucket.raw.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "raw" {
  bucket = aws_s3_bucket.raw.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "raw" {
  bucket = aws_s3_bucket.raw.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# S3 bucket for curated, partitioned Parquet data
resource "aws_s3_bucket" "curated" {
  bucket = var.curated_bucket_name

  tags = merge(
    var.tags,
    {
      Name        = "curated-${var.environment}"
      Environment = var.environment
      ManagedBy   = "terraform"
      Tier        = "curated"
    }
  )
}

resource "aws_s3_bucket_versioning" "curated" {
  bucket = aws_s3_bucket.curated.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "curated" {
  bucket = aws_s3_bucket.curated.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "curated" {
  bucket = aws_s3_bucket.curated.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# Glue Data Catalog database
resource "aws_glue_catalog_database" "default" {
  name         = var.glue_database_name
  description  = "Glue database for ${var.environment} ELT pipeline"
  location_uri = "s3://${var.curated_bucket_name}/"

  tags = merge(
    var.tags,
    {
      Name        = var.glue_database_name
      Environment = var.environment
      ManagedBy   = "terraform"
    }
  )
}

# Athena workgroup for querying curated data
resource "aws_athena_workgroup" "default" {
  name        = var.athena_workgroup_name
  description = "Athena workgroup for ${var.environment} ELT pipeline"

  configuration {
    enforce_workgroup_configuration    = true
    publish_cloudwatch_metrics_enabled = true

    result_configuration {
      output_location = "s3://${var.curated_bucket_name}/athena-results/"
      encryption_configuration {
        encryption_option = "SSE_S3"
      }
    }
  }

  tags = merge(
    var.tags,
    {
      Name        = var.athena_workgroup_name
      Environment = var.environment
      ManagedBy   = "terraform"
    }
  )
}