---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 20
titulo: "Secret como Volume"
duracao: "02:44"
status: transcrita
conteudo_id: 775
video_id: "e1afb719-6a07-4539-9ebf-06f486f9df22"
temas: []
---

# Secret como Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [ConfigMap como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a19-configmap-como-volume.md) · [Introdução](../m12-ingress-controller/dp06-m12-a01-introducao.md) →

## Conteúdo

Manifesto

```yaml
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
    nodePort: 30000
  type: LoadBalancer
```

Página HTML

```text
<html>
<head>
    <title>
        Página de Teste do Curso</title>
</head>

<body>
    <h1>
        Página de Teste do Curso
    </h1>
</body>
</html>
```

## Transcrição

**[00:00]** Para fazer no secret, o processo é praticamente o mesmo. A gente só vai mudar aqui o config map e vai utilizar o secret. É claro que a gente tem que criar o secret primeiro. Então, vamos fazer isso. Eu vou vir aqui, vou dar um cria. Primeiro, eu vou fazer o seguinte. Eu vou deletar aqui tudo. Cubectl delete-f deployment. Só para a gente ver que realmente funcionou. Vou vir aqui. Não tá funcionando mais e a gente vai fazer aqui o seguinte a gente vai executar aqui o clube CTL que a gente Secret vou criar aqui ele do modo generic certo vou chamar ele aqui de página traçonex. E aí eu vou botar aqui from file.

**[00:48]** E eu vou botar aqui o arquivo. Barra index.html. Criei aqui. Certo? E agora eu vou simplesmente mudar aqui. Eu vou botar config map. Ao invés de ser o config map eu vou botar aqui o secret. Certo? ao invés de ser config map eu vou botar aqui o secret certo e aqui eu vou definir o secret name que vai ser o nome da minha secret não muda aqui nada só realmente aqui o tipo de volume que eu vou utilizar e aí se eu verificar aqui primeiro kubectl get secret, eu tenho aqui o meu secret criado opa, fiz besteira aqui no caso está em gin, não está em ginex já ia fazer besteira no caso eu vou botar aqui não preciso nem consertar o nome beleza, agora eu venho aqui, kubectl apply, menos f deployment, aplico aqui, lei vai criar o bctr get pode aqui o rodão rodou agora há pouco eu vi aqui com bctr get serve ele vai ficar aqui criando mas não tem problema a gente pode fazer o seguinte, ó, kubectl port forward, botando aqui o meu service como o nginx.

**[02:11]** E aí eu mapeio aqui a porta 8080, com a porta 80, beleza? Ele vai apontar aqui localmente. Eu posso pegar aqui, ó, localhost, botar aqui 8080 e tá lá, página de teste do curso. Então, eu posso utilizar tanto o ConfigMap quanto o Secret para criar arquivos de configuração para rodar nos meus containers. E aí, caso eu não consiga utilizar a variável de ambiente, tenha que utilizar arquivo, eu consigo utilizar sem ter que recriar nenhuma imagem.

---

← [ConfigMap como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a19-configmap-como-volume.md) · [Introdução](../m12-ingress-controller/dp06-m12-a01-introducao.md) →
