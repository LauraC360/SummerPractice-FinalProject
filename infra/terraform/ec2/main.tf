resource "aws_instance" "app" {
  ami                    = "ami-07e075f00c26b085a"
  instance_type          = var.instance_type
  subnet_id              = var.subnet_id
  vpc_security_group_ids = [var.sg_id]
  key_name               = var.key_name
  associate_public_ip_address = true
  user_data              = var.user_data
}