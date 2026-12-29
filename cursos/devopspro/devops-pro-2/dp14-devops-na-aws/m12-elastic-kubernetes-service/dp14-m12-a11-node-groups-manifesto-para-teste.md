---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 11
titulo: "Node Groups - Manifesto para teste"
duracao: ""
status: material
conteudo_id: 1016
video_id: ""
temas: []
---

# Node Groups - Manifesto para teste

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [Node Groups](../m12-elastic-kubernetes-service/dp14-m12-a10-node-groups.md) · [Terraform Módulo EKS](../m12-elastic-kubernetes-service/dp14-m12-a12-terraform-modulo-eks.md) →

## Conteúdo

```

apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx
        resources:
          limits:
            memory: "128Mi"
            cpu: "500m"
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: nginx
spec:
  selector:
    app: nginx
  ports:
  - port: 80
    targetPort: 80
  type: LoadBalancer
```

---

← [Node Groups](../m12-elastic-kubernetes-service/dp14-m12-a10-node-groups.md) · [Terraform Módulo EKS](../m12-elastic-kubernetes-service/dp14-m12-a12-terraform-modulo-eks.md) →
