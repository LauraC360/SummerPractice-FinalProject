# SummerPractice-FinalProject

## Overview
This project is a full-stack web application deployed on AWS, featuring:

- **Frontend:** React (Dockerized)
- **Backend:** Python Flask / Node.js API (Dockerized)
- **Database:** PostgreSQL (RDS)
- **Infrastructure:** EC2, VPC, Security Groups (Terraform + Ansible)
- **CI/CD:** GitHub Actions for automated build & deploy
- **Observability:** CloudWatch

## Project Structure
myapp/ <br>
├─ backend/ <br>
├─ frontend/ <br>
├─ infra/ <br>
│ ├─ terraform/ <br>
│ └─ ansible/ <br>
├─ docker-compose.yml <br>
└─ .github/workflows/deploy.yml <br>

## Setup
### 1. Clone
bash <br>
git clone <https://github.com/LauraC360/SummerPractice-FinalProject.git> <br>
cd myapp <br>

### 2. Deploy infrastructure
bash <br>
git clone https://github.com/LauraC360/SummerPractice-FinalProject.git<br>
cd myapp <br>

### 2. Deploy infra
cd infra/terraform <br>
terraform init <br> 
terraform apply -var="db_password=<YOUR_DB_PASSWORD>"

### 3. EC2 Configuration
cd ../ansible
ansible-playbook -i hosts.ini playbook.yml

### 4. Deployment
docker-compose up -d