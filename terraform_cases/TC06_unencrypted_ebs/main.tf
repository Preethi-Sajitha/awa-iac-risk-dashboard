resource "aws_ebs_volume" "unencrypted_volume" {
  availability_zone = "eu-west-2a"
  size              = 10
  encrypted         = false

  tags = {
    Name = "unencrypted-ebs-test"
  }
}