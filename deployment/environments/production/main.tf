terraform {
  required_version = ">= 1.5.0"

  backend "s3" {
    bucket         = "rj-batch-platform-terraform-state"
    key            = "production/terraform.tfstate"
    region         = "us-east-1"
    use_lockfile   = true
    encrypt        = true
  }

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

module "data_lake" {
  source = "../../modules/data_lake"

  environment         = "production"
  region              = var.region
  bucket_name         = var.bucket_name
  glue_database_name  = var.glue_database_name
  athena_workgroup_name = var.athena_workgroup_name
  tags                = var.tags
}