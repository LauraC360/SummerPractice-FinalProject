resource "aws_db_subnet_group" "main" {
  name       = "rds_subnet_group"
  subnet_ids = [var.subnet_id]
}

resource "aws_db_instance" "postgres" {
  identifier = "database-1"
  allocated_storage      = 20
  engine                 = "postgres"
  engine_version         = "15.2"
  instance_class         = "db.t4g.micro"
  db_name                   = "postgres"
  username               = var.db_username
  password               = var.db_password
  vpc_security_group_ids = [var.sg_id]
  db_subnet_group_name   = aws_db_subnet_group.main.name
  skip_final_snapshot    = true
  publicly_accessible    = false
}