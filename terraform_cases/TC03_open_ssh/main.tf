resource "aws_security_group" "open_ssh" {
  name        = "open-ssh-test"
  description = "Deliberately insecure SSH test"

  ingress {
    description = "SSH open to all internet addresses"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}