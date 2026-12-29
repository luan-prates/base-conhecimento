---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "S3"
aula: 9
titulo: "S3 Terraform Backend Configuration"
duracao: ""
status: material
conteudo_id: 994
video_id: ""
temas: []
---

# S3 Terraform Backend Configuration

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [S3](dp14-m09-s3.md)

← [Criação de S3 com Terraform](../m09-s3/dp14-m09-a08-criacao-de-s3-com-terraform.md) · [Introdução](../m10-ecr/dp14-m10-a01-introducao.md) →

## Conteúdo

Docs Terraform: [https://developer.hashicorp.com/terraform/language/settings/backends/s3](https://developer.hashicorp.com/terraform/language/settings/backends/s3)

```
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "5.65.0"
    }
  }
  backend "s3" {
    bucket = "fsv1-terraform-state"
    key    = "state/terraform.tfstate"
    region = "us-east-1"
  }
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_vpc" "aula_vpc" {

  cidr_block = "10.0.0.0/16"
  tags = {
    Name = "aula_vpc"
  }
}
```

---

← [Criação de S3 com Terraform](../m09-s3/dp14-m09-a08-criacao-de-s3-com-terraform.md) · [Introdução](../m10-ecr/dp14-m10-a01-introducao.md) →
