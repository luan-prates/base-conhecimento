---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 5
titulo: "Security Context - Linux Capabilities"
duracao: "06:05"
status: transcrita
conteudo_id: 856
video_id: "55c2a86e-da34-4c2d-81cf-3a5c130f9961"
temas: []
---

# Security Context - Linux Capabilities

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Security Context - Tratando volume e File System](../m17-seguranca/dp06-m17-a04-security-context-tratando-volume-e-file-system.md) · [Autenticação, Autorização e Admissão](../m17-seguranca/dp06-m17-a06-autenticacao-autorizacao-e-admissao.md) →

## Conteúdo

Manifesto Inicial

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: dind
spec:
  selector:
    matchLabels:
      app: dind
  template:
    metadata:
      labels:
        app: dind
    spec:
      containers:
      - name: dind
        image: docker:dind
        ports:
        - containerPort: 8080
```

## Transcrição

**[00:00]** E como eu disse, eu também posso utilizar o Security Context para adicionar execução de modo privilegiado no meu container. E adicionar e remover Linux Capability, que são permissões de escalar certos serviços dentro do Linux. Então eu vou fazer aqui o seguinte, eu vou voltar aqui, vou sair aqui do meu container e vou executar aqui o kubectl delete-f deployment vou remover aqui o que eu tenho executando agora eu vou fazer o seguinte eu vou pegar aqui uma outra aplicação certo vou abrir aqui o meu vs code certo e vou executar aqui certo vir aqui para beleza e agora eu vou pegar aqui o conteúdo deixa eu pegar aqui o meu manifesto ele vai estar aí embaixo na plataforma também e basicamente é uma aplicação não contém ele aqui onde eu tô executando o docker em doc se você não sabe o docker em docker é uma imagem onde eu consigo executar o docker dentro do doc eu consigo executar containers dentro do meu container mas para fazer isso eu preciso estar executando a minha aplicação é o melhor o meu container em modo privilegiado eu preciso ter permissão aqui total de execução dentro desse meu container.

**[01:30]** Então, vamos ver o que vai acontecer eu executando dessa forma aqui no Kubernetes. Eu vou vir aqui, dar um CRE e vou executar. Kubectl, apply, "-f", deployment. Aqui eu vou executar junto aqui o ótimo a gente acompanhar e sendo criado na vamos fazer aqui agora certo né ver aqui executo e aí beleza ele vai começar aqui a criar de novo revisando o que que eu tô fazendo aqui eu tô executando meu pode com container utilizando docker em docker o meu objetivo aqui é executar containers docker dentro do meu container docker se você não sabe muito bem esse conceito tem lá no curso de docker onde eu falo especificamente como utilizar e os benefícios de você utilizar o docker em docking aqui, você já começa a ver que ele está dando erro por quê? porque esse cara não tem permissão de execução se eu pegar aqui, kubectl sai daqui primeiro kubectl logs colocar aqui, ele mostra que eu não tenho permissão permissão negada, por quê?

**[02:44]** ele inclusive pergunta, você por acaso é usuário root? Provavelmente aqui ele está rodando como root, mas eu não tenho a execução de modo privilegiado, eu não tenho permissão para executar esse cara. Então a gente vai fazer aqui, alterar esse carinha aqui executando com a capa bit correta adicionando aqui o modo privilegiado primeiro eu quero te mostrar como eu posso adicionar capa bits eu posso ver aqui ó e adicionar no security context aqui do meu container, eu posso definir as capabilites, certo? E aí eu posso dropar, posso fazer um drop aqui das capabilites e botar aqui, por exemplo, o alfa, dropar todas e adicionar aqui também uma capabilite específica, como por exemplo, deixa eu, opa, como por exemplo aqui o net bind service, certo?

**[03:47]** Mas no caso aqui eu não vou utilizar essa capa bit, eu tenho que realmente executar em modo privilegiado. Então eu vou vir aqui e vou colocar aqui, ó, privilegiado igual a true. Então dessa forma, ah não, tem que tirar aqui o kb Então dessa forma aqui Eu estou executando em modo Privilegiado Se eu atualizar esse cara Vira aqui com apply Ele vai fazer aqui o processo novamente E agora O meu container vai poder Executar de modo privilegiado e aí o docker em docker vai funcionar. Olha lá, já está funcionando. Se eu pegar aqui agora e executar kubectl exec-it, colocar aqui o meu nome do pod, botar aqui o barra é barra bim barra beche na ele vai executar que o pac que aconteceu a eu tenho aqui o beche não tenho aqui só o sh beleza aqui ó dom que se eu botar aqui ru é mais eu tô como root e se eu vir aqui ó doc beleza ver que o doc container run menos de enginex eu consigo lá executar é um container dentro do meu container que está sendo executado dentro do meu pós olha que maneiro eu consigo fazer isso no cobranete também não preciso fazer isso diretamente só no doc certo eu vi aqui o doc container rs aqui a

**[05:31]** beleza está funcionando está rodando aqui é de boa certo então um cuidado também na hora de você utilizar o modo privilegiado porque você está dando um alto grau de acesso ao seu container. Então, se alguém invadir esse container, vai ter praticamente acesso total e pode atacar vulnerabilidades, achar brechas dentro do container e, consequentemente, também dentro do seu cluster Kubernetes. Então, tem que tomar cuidado com a execução em modo privilegiado.

---

← [Security Context - Tratando volume e File System](../m17-seguranca/dp06-m17-a04-security-context-tratando-volume-e-file-system.md) · [Autenticação, Autorização e Admissão](../m17-seguranca/dp06-m17-a06-autenticacao-autorizacao-e-admissao.md) →
