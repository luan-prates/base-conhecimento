---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ingress Controller"
aula: 8
titulo: "Default Backend"
duracao: "05:28"
status: transcrita
conteudo_id: 792
video_id: "68c1add7-7e7d-4212-90bb-bb7b9af9eada"
temas: []
---

# Default Backend

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ingress Controller](dp06-m12-ingress-controller.md)

← [Prefix vs Exact](../m12-ingress-controller/dp06-m12-a07-prefix-vs-exact.md) · [Ingress Baseado em domínio](../m12-ingress-controller/dp06-m12-a09-ingress-baseado-em-dominio.md) →

## Conteúdo

Código do NGINX

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
spec:
  replicas: 2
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
```

## Transcrição

**[00:00]** Olha, eu tenho certeza que você já está querendo meter a mão aí e colocar a regra de Ingress baseada em domínio. Mas antes, eu quero mostrar para você um outro recurso do Ingress Controller, onde eu posso definir aqui outras regras. Eu vou abrir aqui o meu VS Code e a gente viu no início uma regra aqui, a regra inicial não nosso ingress simples onde eu colocava aqui tudo funcionando o default qualquer um que não batesse aqui com essas regras de ingress aqui do path ou do domínio que a gente vai fazer depois ele viria para esse cara aqui mas eu vou fazer o, eu vou tirar essa regra aqui também, eu vou deletar essas regras, botar aqui delete-f o ingress, certo?

**[00:50]** Porque eu quero mostrar também para você uma outra forma de fazer isso, especificando o default back-end. Funciona mais ou menos da mesma forma. Caso bata ali uma regra que não obedeça aqueles critérios, ele vai para esse default. Então, eu vou deletar aqui todos, vou comentar esse cara aqui e agora eu vou fazer diferente. A gente tem aqui duas aplicações, o WebBlue e aqui o WebGreen. Eu vou fazer o seguinte agora com você. Eu tenho aqui o WebBlue, né? Botei aqui o WebBlue, aqui estava o tá webblue mas é o webgreen aqui embaixo e eu vou fazer o seguinte eu vou pegar aqui também agora e vou adicionar uma aplicação uma terceira aplicação que vai ser um enginex certo vou colocar aqui só mais um terceiro para ele ser o meu default certo código vai estar aí embaixo também relaxa fica tranquilo fica tranquila em relação a isso ele vai estar aí embaixo tá aí é só você adicionar e aplicar vamos até aplicar aqui logo rubictl apply menos f opa menos f aí eu vou colocar aqui o ingress certo e também o deploy ele vai criar aqui o n end next e também vai criar o ingress path novamente não vai adicionar o simples que a gente tinha feito antes, porque agora eu vou adicionar aqui o default, então eu já vou colocar aqui os três traços para criar mais um, e eu vou fazer o seguinte, eu vou pegar aqui a mesma estrutura aqui inicial certo? e vou adicionar aqui no caso eu vou tirar aqui o annot estrutura aqui inicial certo e vou adicionar aqui no caso vou tirar aqui o anotation certo só quero essa estrutura inicial vou colocar aqui um default vou manter o ingress class name só que ao invés de

**[02:36]** colocar aqui uma rule uma regra nova de redirecionamento eu vou definir aqui o default back-end vou botar aqui back-end dessa forma aqui certo e aí o default back-end vai ser o service ok e eu vou colocar aqui o name nginx certo e aqui o porte vai ser o number 80 certo dessa forma aqui ok então ok beleza coloquei aqui e agora eu vou aplicar esse cara. Kubectl. Apply.

**[03:25]** Menos F. Deploy.yaml. Ah, no deploy.yaml já foi. Vou botar aqui o ingress. Vou aplicar. Olha lá. E criou o ingress default. Se eu vir aqui. Kubectl. Get ingress. Está aqui. Ele está com o ingress path. Aqui com o endereço. E aqui com o endereço e aqui também o host e se eu vir aqui agora kubectl describe ingress default opa, ah, describe ingress vou botar aqui, faz certo que dá certo ingress, aqui ele bota aqui qualquer host, qualquer path você vê que é diferente Faz certo que dá certo. Ingress. Aqui, ó. Ele bota aqui, ó. Qualquer host, qualquer path, né? Você vê que é diferente lá do simples que ele tinha aqui o path raiz.

**[04:15]** Aqui, no caso, ele aceita qualquer coisa. Então, agora vamos testar esse cara. Eu vou vir aqui. Vou atualizar. Aqui, ó. Show de bola. Esse aqui é o blue. Se eu pegar aqui agora, opa, se eu pegar aqui agora o green, deixa eu botar aqui ó, o green, mesma coisa, agora, se eu colocar aqui o domínio sem path, nem green e nem blue, ele vai para o engine x, e não só colocar sem path mas se eu colocar aqui localhost aqui no caso se eu botar blue ele também vai funcionar porque é baseado no path mas se eu colocar aqui outro ele vai para o endnex então você pode utilizar o default backend também. Inclusive o default backend ele pode estar aqui junto no ingress com as regras. Você pode colocar aqui certo? Sem problema nenhum. Default backend que vai funcionar também certo? Então esse é um outro recurso que é muito importante você ter definido no ingress controller. Agora vamos falar aqui, vamos mostrar como trabalhar com o domínio.

---

← [Prefix vs Exact](../m12-ingress-controller/dp06-m12-a07-prefix-vs-exact.md) · [Ingress Baseado em domínio](../m12-ingress-controller/dp06-m12-a09-ingress-baseado-em-dominio.md) →
