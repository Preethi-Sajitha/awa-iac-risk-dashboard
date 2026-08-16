resource "aws_kms_key" "rotation_disabled" {
  description         = "KMS key with rotation disabled"
  enable_key_rotation = false
}