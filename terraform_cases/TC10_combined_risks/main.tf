resource "aws_security_group" "combined_open_access" {
  name = "combined-open-access-test"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_ebs_volume" "combined_unencrypted_volume" {
  availability_zone = "eu-west-2a"
  size              = 10
  encrypted         = false
}

resource "aws_kms_key" "combined_rotation_disabled" {
  description         = "Combined test KMS key"
  enable_key_rotation = false
}