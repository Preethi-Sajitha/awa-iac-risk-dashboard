resource "aws_security_group" "open_rdp" {
  name        = "open-rdp-test"
  description = "Deliberately insecure RDP test"

  ingress {
    description = "RDP open to all internet addresses"
    from_port   = 3389
    to_port     = 3389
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