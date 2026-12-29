---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 11
titulo: "Service Account - Autenticação para o Container Registry"
duracao: "09:07"
status: transcrita
conteudo_id: 862
video_id: "644a8eda-87a3-4d40-9731-600e56713034"
temas: []
---

# Service Account - Autenticação para o Container Registry

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Service Account - Criação do Secret](../m17-seguranca/dp06-m17-a10-service-account-criacao-do-secret.md) · [RBAC - Introdução](../m17-seguranca/dp06-m17-a12-rbac-introducao.md) →

## Conteúdo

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
        image: fabricioveronez/conversao-priv:v1
        ports:
        - containerPort: 8080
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

**[00:00]** Bom, como eu já disse antes nos outros vídeos, uma das coisas que eu posso fazer aqui também com o CERC account é vincular a autenticação aos meus repositórios de containers privados. Então, se eu quero trabalhar com uma imagem privada, seja no Docker Hub, num ACR, num ECR da vida, na AWS, no Azure, da vida na AWS, no Azure, eu consigo vinculando a minha credencial de acesso, que eu vou criar com o Secret, no meu Service Account. E aí eu não preciso fazer a configuração direto no meu deployment, no meu template do pod. Já que ele vai estar vinculado ao Service Account, se eu simplesmente utilizar o Service Account, eu já vou ter as credenciais. Então vamos fazer isso aqui agora na primeiro passo que eu vou ter que fazer aqui é criar um repositório privado então eu tô aqui já com meu docker hub aberto e eu vou fazer o seguinte eu vou utilizar aqui o conversão temperatura também já tem aqui né o cadê aqui o nome imagem a conversão temperatura eu vou criar um conversão temperatura privado tá colocar aqui vou criar aqui o meu repositório chover aqui no doc hub vou criar aqui o repositório botar aqui o nome dele botar aqui privado lembrando que como a minha conta é gratuita eu tenho direito aqui ó a um repositório privado para testar então vou utilizar esse carinha aqui vou criar ele aqui certo e agora eu vou fazer o seguinte já que ele tá criado aqui na o meu repositório eu vou fazer o seguinte eu vou baixar aqui o meu a minha imagem conversão

**[01:40]** temperatura aqui com bicetério vou usar aqui e mais de um na Fabrício Veronese deixa eu pegar aqui o nome nada vou pegar aqui o nome da minha imagem na Fabrício Veronese conversão temperatura eu vou fazer aqui o pulo da minha imagem certo ele vai baixar aqui a imagem para o meu ambiente local e eu terminar aqui é rapidinho quer dizer, depende da internet, minha internet aqui está um pouquinho mais lenta, mas vamos conseguir está terminando aqui já fez o download agora ele vai descompactar e aí eu vou conseguir utilizar aqui, demorou um pouquinho mas vamos lá aí terminando aqui o download né baixando aqui as minhas camadas que que eu vou fazer aqui eu vou renomear essa imagem aqui para o conversão temperatura privado e a gente vai utilizar esse cara aqui num depois a gente vai criar o que é por novamente só que utilizando essa imagem certo então aqui ó e terminou agora eu vou utilizar aqui o docker tag na para mudar aqui o melhor para adicionar aqui mas esse nome na imagem que no caso vai ser aqui o privado botar aqui V1 também e aí se eu executar docker imgfs aqui né o conversão temperatura privado e o V1 e o conversão temperatura aqui normal né e os dois com V1 no caso vou colocar vou pegar aqui o nome e vou executar o docker push na para env aqui, vou botar aqui V1, certo?

**[03:28]** E enquanto ele sobe aqui, o que eu vou fazer? Na verdade ele vai ser rapidinho, porque essa imagem já existe lá. Deixa eu até vir aqui no privado, dar um refresh e a gente vai ver que a imagem vai aparecer aqui. Vamos lá, de novo. Deixa eu botar aqui de novo, já apareceu. E aí agora eu vou fazer o seguinte, eu vou deletar esse deploy atual vou pegar aqui get pod aqui ó eu vou deletar esse carinha aqui kubectl delete-f deployment pra ele deletar aqui tudo beleza ele não achou aqui o meu secret, beleza? Não tem problema, certo? Eu já tinha removido ele, ok? Eu vou executar aqui, vou até remover ele daqui, certo?

**[04:15]** E agora eu vou fazer o seguinte, eu vou adicionar aqui o privado e vamos ver o que vai acontecer. Vou executar aqui o kubectl apply-f deployment ele vai criar kubectl get pod aqui ó ele já deu erro aqui na hora de pegar a minha imagem claro minha imagem tá privada eu não tenho aqui as credenciais então ele realmente não vai funcionar então o que que eu vou ter que fazer aqui primeiro eu tenho que adicionar as credenciais de acesso no meu docker então o que que eu vou ter que fazer aqui primeiro eu tenho que adicionar as credenciais de acesso no meu docker hub que no caso eu vou fazer aqui utilizando o secret utilizando o secret específico para fazer essa criação na kubectl create secret eu vou chamar esse vai ser do tipo doque registro botar aqui informações doc server e aí eu vou botar aqui https dois pontos barra barra index. Dock ponto aí o barra deu um barra certo vou passar aqui o docker username certo passar ele aqui também docker username e aí eu vou botar aqui o meu username fabrício veronese vou colocar aqui o meu docker e-mail aí eu vou

**[05:57]** botar aqui o meu e-mail que vai ser fabrício veronese arroba gmail.com beleza e aí eu vou passar aqui também o docker password certo vai ser aqui o meu a minha senha do usuário que no caso eu vou puxar aqui para mim outra tela para colocar aqui a senha e vou executar aqui a criação certo eu botar aqui no caso você vai fazer a mesma coisa aí certo de um enter aqui ok agora eu volto beleza e se eu ver aqui cubctl get secret tem aqui o meu secret criado com as minhas informações de acesso agora o, o que eu vou fazer aqui?

**[06:45]** Ao invés de colocar essa configuração aqui no meu pod, no template aqui do meu pod, o que eu vou fazer? Eu vou adicionar aqui no service account. E aí eu coloco aqui, ó, image full secret. E aí eu coloco o nome da minha secret, que é doc hub-alf, certo? e aí eu vou aplicar esse cara agora deixa eu ver aqui só que se é esse nome mesmo que eu coloquei vou colar beleza é esse carinha aqui mesmo então agora que que eu vou fazer executo kubectl a falt, ó, botei aqui só o nome, mas na verdade eu tenho que botar aqui o name, né, faz certo que dá certo, faltou aqui colocar o campo name, docker hub, alf, e aí sim, agora Kubectl, apply, menos f, deployment, aqui ó, ele fez a criação, né, e agora, como eu tô utilizando aqui esse serviço account é no meu pode ele já vai ter as credenciais então se eu vir aqui agora tudo ctr e at pode a e nada do erro vamos ver aqui novamente vamos ver aqui o que aconteceu vamos fazer o seguinte é o b kubectl delete pod.

**[08:06]** Vou restartar esse cara. Pra ele pegar ali a credencial novamente. Ah lá. Vamos ver se ele vai agora funcionar. É porque eu tava utilizando ali o anterior, né? Não foi recriado. Então eu deletei aqui pra ele pegar as credenciais novamente. Mas aqui, ó. Agora ele foi. Tá vendo? É importante levar em consideração isso você já colocou pode ser criado nem simplesmente alterou ao certo acalm que eu tenho que dele tap e pegar as credenciais de novo então agora ele está executando certo então é importante você levar isso em consideração de get pode ela está, olha lá, tá rodando então agora eu consigo trabalhar também dessa forma com repositórios privados você pode escolher entre colocar aqui o...

**[08:58]** autenticação, a eSync, a autenticação no service account ou você pode escolher colocar aqui no pod aí vai do que você achar melhor

---

← [Service Account - Criação do Secret](../m17-seguranca/dp06-m17-a10-service-account-criacao-do-secret.md) · [RBAC - Introdução](../m17-seguranca/dp06-m17-a12-rbac-introducao.md) →
