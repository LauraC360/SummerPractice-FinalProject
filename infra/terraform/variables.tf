variable "aws_region" {
  description = "AWS region to deploy"
  default     = "eu-north-1"
}

variable "instance_type" {
  description = "EC2 instance type"
  default     = "t3.micro"
}

variable "key_name" {
  description = "EC2 key pair name for SSH access"
  type        = string
}

variable "db_username" {
  description = "Postgres username"
  type        = string
  default     = "postgres"
}

variable "db_password" {
  description = "Postgres password"
  type        = string
  sensitive   = true
}