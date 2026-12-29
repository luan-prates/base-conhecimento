---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 8
titulo: "Arquivos Roles EKS"
duracao: ""
status: material
conteudo_id: 1013
video_id: ""
temas: []
---

# Arquivos Roles EKS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Criação das Roles](../m12-elastic-kubernetes-service/dp14-m12-a07-criacao-das-roles.md) · [Cluster EKS](../m12-elastic-kubernetes-service/dp14-m12-a09-cluster-eks.md) →

## Conteúdo

```

# IAM Role para o EKS 
resource "aws_iam_role" "eks_master_role" {
  name = "aula-eks-master-role"

  assume_role_policy = jsonencode({
    "Version" : "2012-10-17",
    "Statement" : [
      {
        "Effect" : "Allow",
        "Principal" : {
          "Service" : "eks.amazonaws.com"
        },
        "Action" : "sts:AssumeRole"
      }
    ]
  })
}

# Associando a policy AmazonEKSClusterPolicy ao IAM Role do EKS
resource "aws_iam_role_policy_attachment" "eks-AmazonEKSClusterPolicy" {
  policy_arn = "arn:aws:iam::aws:policy/AmazonEKSClusterPolicy"
  role       = aws_iam_role.eks_master_role.name
}

# IAM Role para o EKS Node Group 
resource "aws_iam_role" "eks_nodegroup_role" {
  name = "aula-eks-nodegroup-role"

  assume_role_policy = jsonencode({
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "ec2.amazonaws.com"
      }
    }]
    Version = "2012-10-17"
  })
}

# Associando a policy AmazonEKSWorkerNodePolicy ao IAM Role do EKS Node Group
resource "aws_iam_role_policy_attachment" "eks-AmazonEKSWorkerNodePolicy" {
  policy_arn = "arn:aws:iam::aws:policy/AmazonEKSWorkerNodePolicy"
  role       = aws_iam_role.eks_nodegroup_role.name
}

# Associando a policy AmazonEKS_CNI_Policy ao IAM Role do EKS Node Group
resource "aws_iam_role_policy_attachment" "eks-AmazonEKS_CNI_Policy" {
  policy_arn = "arn:aws:iam::aws:policy/AmazonEKS_CNI_Policy"
  role       = aws_iam_role.eks_nodegroup_role.name
}

# Associando a policy AmazonEC2ContainerRegistryReadOnly ao IAM Role do EKS Node Group
resource "aws_iam_role_policy_attachment" "eks-AmazonEC2ContainerRegistryReadOnly" {
  policy_arn = "arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryReadOnly"
  role       = aws_iam_role.eks_nodegroup_role.name
}
```

---

← [Criação das Roles](../m12-elastic-kubernetes-service/dp14-m12-a07-criacao-das-roles.md) · [Cluster EKS](../m12-elastic-kubernetes-service/dp14-m12-a09-cluster-eks.md) →
