resource "aws_db_instance" "public_database" {
  identifier             = "public-database-test"
  allocated_storage      = 20
  engine                 = "mysql"
  engine_version         = "8.0"
  instance_class         = "db.t3.micro"
  username               = "testadmin"
  password               = "InsecurePassword123!"
  publicly_accessible    = true
  storage_encrypted      = false
  skip_final_snapshot    = true
}