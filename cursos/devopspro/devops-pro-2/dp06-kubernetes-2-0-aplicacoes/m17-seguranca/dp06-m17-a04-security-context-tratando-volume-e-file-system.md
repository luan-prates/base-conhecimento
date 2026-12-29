---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 4
titulo: "Security Context - Tratando volume e File System"
duracao: "04:32"
status: transcrita
conteudo_id: 855
video_id: "5e0c4669-c6c2-4390-a181-0292fa5c7794"
temas: []
---

# Security Context - Tratando volume e File System

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Security Context - Definição de usuário e grupo](../m17-seguranca/dp06-m17-a03-security-context-definicao-de-usuario-e-grupo.md) · [Security Context - Linux Capabilities](../m17-seguranca/dp06-m17-a05-security-context-linux-capabilities.md) →

## Conteúdo

Manifesto Inicial

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: fabricioveronez/conversao-temperatura:v1
        ports:
        - containerPort: 8080
        volumeMounts:
          - mountPath: /temp-dir
            name: tmp-vol
      - name: nginx
        image: nginx
        ports:
        - containerPort: 80
        volumeMounts:
          - mountPath: /temp-dir
            name: tmp-vol
      volumes:
        - name: tmp-vol
          emptyDir: {}
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 8080
  type: LoadBalancer
```

## Transcrição

**[00:00]** Agora vamos ver como é que eu consigo alterar com o Security Context o permissionamento em relação ao sistema de arquivo dentro do meu container. Eu vou fazer aqui o seguinte, eu vou trocar aqui a configuração desse pod, eu vou mudar aqui o template dele, eu vou adicionar um volume aqui no meu pod. Vou colocar aqui um volume que eu vou chamar de volume temporário mesmo tá um tempo é volto certo e esse cara eu vou utilizar aqui um empty tá vai ser que um volume temporário mesmo não vou estar trabalhando aqui em memória então não tem problema a ideia aqui é mostrar para você o permissionamento realmente é de volume de diretórios.

**[00:46]** Então, eu vou montar esse volume aqui no meu container conversão temperatura. Então, eu vou vir aqui e vou botar um volume mount, certo? E aqui no caso, eu vou botar o path como barra tempG certo simples assim eu vou mapear aqui esse volume tão simples quanto isso só criei aqui esse volume e aí vamos atualizar aqui esse cara numa apply aqui beleza num watch aqui kubectl kubectl get pod certo para a gente vê aqui o pod sendo criado beleza lá já foi rapidinho pegar aqui o nome do pod E aí agora a gente vai entrar no terminal cubctl exec-it colocando aqui o nome do pod barra bin barra bash beleza ó, já está aqui em execução.

**[01:45]** Aqui eu tenho o meu pod rodando como o node. E aí eu vou subir aqui um diretório e dar um ls. Está aqui, ó, o meu diretório. Tempd. Se eu vir aqui e der um ls menos l, olha só que interessante. O usuário aqui do tempd, no caso aqui, está como o root. Agora, eu não quero fazer isso. Eu quero alterar aqui a propriedade desse meu diretório. Eu vou fazer isso como? Vou adicionar aqui no meu security context. Eu vou adicionar aqui o fs, o file system group, certo? Dessa forma aqui. E aí eu coloco aqui o usuário como group, certo? dessa forma aqui e aí eu coloco aqui o usuário como 1000, certo? e aí eu executo esse cara num exit, certo?

**[02:34]** e vou executar esse carinha aqui, deixa eu ver aqui novamente, num apply ah, esse é um ponto importante o fs group eu tenho que botar a nível de pod. Então esse cara aqui não está. Aqui no caso eu estou botando a nível de container. Então eu não posso fazer isso. Eu vou colar aqui, só para a gente aproveitar a estrutura. E vou colocar aqui, dessa forma aqui. Esse fs-group aqui, mil sai. Então aqui eu estou dizendo que esse cara vai ser do grupo é nude no caso aqui do meu contém então vem aqui agora um apoi a beleza então é importante se ligar nisso é que esse grupo é a nível de pode não a nível de contêiner rubi ctr é guete pode tá aqui ó em execução Vamos rodar esse cara Cumbctl Exec Opa, exec-it Bota aqui Certo?

**[03:33]** Barra bin, barra bash Beleza? Olha lá, estou aqui com o meu usuário node Deixa eu subir aqui mais um nível Ls, está aqui o meu tempd Mas eu viro aqui Ls-l, olha lá, mudou aqui, eu estou como usuário root, mas o grupo a que pertence aqui o tempd é o grupo node, então o fs-grupo, ele especifica qual é o id do grupo de usuário que vai pertencer aqui o file system. Lembrando, ele é a nível de pod, ele não pode ser definido aqui a nível de container, beleza? Então se liga nisso e utiliza esse cara quando você quiser especificar o grupo de usuário de um file system aqui dentro do seu pod. Isso aqui é fundamental quando a gente fala em permissionamento de arquivos, principalmente quando a gente compartilha volumes aqui entre vários containers.

---

← [Security Context - Definição de usuário e grupo](../m17-seguranca/dp06-m17-a03-security-context-definicao-de-usuario-e-grupo.md) · [Security Context - Linux Capabilities](../m17-seguranca/dp06-m17-a05-security-context-linux-capabilities.md) →
