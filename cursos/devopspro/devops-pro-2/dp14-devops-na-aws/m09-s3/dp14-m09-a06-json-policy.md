---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "S3"
aula: 6
titulo: "JSON policy"
duracao: ""
status: material
conteudo_id: 993
video_id: ""
temas: []
---

# JSON policy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [S3](dp14-m09-s3.md)

← [Criação bucket](../m09-s3/dp14-m09-a05-criacao-bucket.md) · [S3 Backend](../m09-s3/dp14-m09-a07-s3-backend.md) →

## Conteúdo

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::fsv-aula-02/*"
        }
    ]
}
```

---

← [Criação bucket](../m09-s3/dp14-m09-a05-criacao-bucket.md) · [S3 Backend](../m09-s3/dp14-m09-a07-s3-backend.md) →
