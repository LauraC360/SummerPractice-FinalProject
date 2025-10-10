provider "aws" {
  region = "eu-north-1"
}

module "vpc" {
  source = "./vpc"
}

module "sg" {
  source = "./security_groups"
  vpc_id = module.vpc.vpc_id
}

module "app_ec2" {
  source       = "./ec2"
  subnet_id    = module.vpc.public_subnet_id
  sg_id        = module.sg.app_sg_id
  instance_type = "t3.micro"
  key_name     = "keypair-ec2"
}

module "rds" {
  source    = "./rds"
  subnet_id = module.vpc.private_subnet_id
  sg_id     = module.sg.rds_sg_id
  db_username = var.db_username
  db_password = var.db_password
}