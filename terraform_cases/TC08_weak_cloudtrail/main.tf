resource "aws_s3_bucket" "cloudtrail_bucket" {
  bucket = "research-cloudtrail-test-bucket"
}

resource "aws_cloudtrail" "weak_trail" {
  name                          = "weak-cloudtrail-test"
  s3_bucket_name                = aws_s3_bucket.cloudtrail_bucket.id
  enable_logging                = false
  enable_log_file_validation    = false
  include_global_service_events = false
  is_multi_region_trail         = false
}