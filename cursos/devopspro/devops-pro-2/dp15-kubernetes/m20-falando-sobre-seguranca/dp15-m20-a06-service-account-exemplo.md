---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Falando sobre Segurança"
aula: 6
titulo: "Service Account Exemplo"
duracao: "09:52"
status: transcrita
conteudo_id: 155
video_id: "daaf7f5d-e5b7-4a04-8d56-bbb8dc0aba1b"
temas: []
---

# Service Account Exemplo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Falando sobre Segurança](dp15-m20-falando-sobre-seguranca.md)

← [ServiceAccount e RBAC](../m20-falando-sobre-seguranca/dp15-m20-a05-serviceaccount-e-rbac.md) · [Criando Roles](../m20-falando-sobre-seguranca/dp15-m20-a07-criando-roles.md) →

## Transcrição

**[00:00]** Bom, como exemplo aqui para permissionamento, eu criei um dashboard feito em C Sharp para testar exatamente isso, o acesso a certos objetos do Kubernetes. O projeto está lá no meu GitHub, deixa eu mostrar aqui para você. GitHub, vem aqui em kubedev, está aqui ó, k8s-dashboard-csharp, esse aqui é o projeto, já tem os yaml, já está tudo certinho, mas nós vamos fazer aqui um deploy do zero, para entender como é que funciona esse permissionamento, eu vou criar aqui ó, dashboard.yaml, e vou fazer aqui o meu deployment api-version apps-v1-kind deployment vou utilizar aqui o autocomplete vocês já conhecem essa estrutura só vou mudar aqui o que precisa k8s dashboard deploy dashboard-decor aqui eu vou colocar esse nome e eu mudo aqui, beleza agora vou colocar aqui a imagem kubedev.io barra k8s dashboard

**[01:42]** no caso eu vou utilizar aqui a porta 80 e para visualizar melhor as exceptions que vão acontecer aqui por conta de permissionamento eu vou colocar aqui o ambiente como ambiente de desenvolvimento asp.net.core como ambiente de desenvolvimento. AspNet Core Environment Vou colocar aqui, Value Development Beleza. beleza criei aqui e agora vou colocar o meu service e completar aqui eu vou colocar k8s 80 80 e esse type aqui vai ser um load balance no caso eu estou utilizando um kubernetes

**[03:22]** live access no scaleway mas você pode utilizar sem problema utilizando o Kind, no caso só vai mudar aqui para o NodePort. Agora eu vou aplicar esse cara, kubectl apply dashboard, apliquei, beleza, vamos dar uma olhada. Curve CTR, get all. Beleza, está tudo rodando. Vamos entrar aqui nesse pod e ver um detalhamento melhor dele. Curve CTR, describe pod. Já tem um pod aqui. Beleza, então aqui eu tenho mais detalhes sobre esse pod que eu estou executando.

**[04:08]** E onde eu quero chegar é exatamente esse cara aqui, esse mount, porque você nota que eu tenho um diretório aqui montado dentro do meu cluster e que ele vem desse token aqui, desse secret que está aqui declarado Vamos dar uma olhada nesse secret CUBICTR, GET, opa, GET SECRETS Aqui, eu tenho um secret criado que é do meu service account Pô, mas eu não botei service account nenhum não mudei nada ali no manifesto isso porque sempre que eu não coloco ele utiliza o service account default não é uma boa prática inclusive utilizar o default sempre um service account para cada elemento que você vai executar no seu cluster Kubernetes.

**[05:07]** Que assim você está criando um permissionamento para ele granular. Você está colocando só o que ele realmente vai precisar utilizar. E para a gente dar uma olhada, kubectl describe secret. Eu vou pegar aqui o nome desse secret e colocar aqui. Aqui, eu tenho o token, o meu certificado e o namespace. Esse ca.crt é o certificado do meu cluster Kubernetes. O namespace, eu tenho aqui o namespace que eu estou e o token é uma chave JWT para poder acessar o meu API server então quer dizer que isso fica dentro do meu pod esse secret vai ficar montado lá dentro do meu pode para utilizar na minha aplicação não dá uma olhada o bictr e é tipo pode o que pegar pode vou entrar em modo é vou entrar nele com barra bin barra bash aqui ó, tô dentro do meu pod certo?

**[06:39]** vou olhar aqui ó tô com a minha aplicação rodando lá o meu dashboard rodando rodando limpar aqui e agora a gente vai dar uma olhada lá no diretório em que vá a rã e que cobernei acessar a casa do direrio do 1ls, eu tenho os arquivos montados dentro do meu pod então se eu der uma olhada aqui em cada um, eu tenho o certificado do cluster kubernetes cadê?

**[07:28]** cat namespace ah, não peguei ah, aqui botou aqui no final deixa eu abrir com o vi aqui que é mais fácil ah, não tem. Mas aqui ó ele mostra o no caso é o certo? E também deixa eu limpar aqui novamente o meu token. Ah lá eu tenho com esse token eu consigo fazer chamada ao meu API Server do Kubernetes diretamente. Então é importantíssimo ter aqui o mínimo de permissionamento possível para o Service Account.

**[08:15]** Porque se alguém invade esse pod e pega esses dados do certificado, a chave de acesso ao API Server, cara, dá para fazer um estrago então muito cuidado com isso aqui bota bem refinado aí o permissionamento agora vamos testar aqui a aplicação ctr get service aqui ó external ip vou pegar aqui um browser pra gente dar uma olhada olha lá meu dashboard e eu vou acessar aqui por exemplo meu deployment exemplo meu deployment.

**[09:11]** Opa, não consegui. Isso por quê? Porque o meu service account ele não tem permissão pra listar os deployments desse desse cluster Kubernetes que ele tá executando. Então, o que que eu vou ter que fazer? Eu vou ter que criar um service account, criar as permissões para esse service account, para que aí sim ele consiga listar os deployments, listar os pods, que se eu colocar aqui, também não vai funcionar. Os services também não. Isso porque não tem permissionamento. Então, agora eu vou fazer esse permissionamento criando um service account específico para essa aplicação aqui.

---

← [ServiceAccount e RBAC](../m20-falando-sobre-seguranca/dp15-m20-a05-serviceaccount-e-rbac.md) · [Criando Roles](../m20-falando-sobre-seguranca/dp15-m20-a07-criando-roles.md) →
