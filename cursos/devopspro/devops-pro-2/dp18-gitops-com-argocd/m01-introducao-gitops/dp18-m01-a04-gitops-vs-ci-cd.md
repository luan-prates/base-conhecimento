---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Introdução GitOps"
aula: 4
titulo: "GitOps vs CI/CD"
duracao: "05:08"
status: transcrita
conteudo_id: 1047
video_id: "5ec1ac86-1b01-490b-b8d2-1a2fdf052242"
temas: []
---

# GitOps vs CI/CD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Introdução GitOps](dp18-m01-introducao-gitops.md)

← [O que é GitOps](../m01-introducao-gitops/dp18-m01-a03-o-que-e-gitops.md) · [Ferramentas de GitOps](../m01-introducao-gitops/dp18-m01-a05-ferramentas-de-gitops.md) →

## Transcrição

**[00:00]** Agora, uma dúvida muito comum que acontece quando começa a estudar o GitOps é achar que GitOps vai substituir as pipelines CICD. Isso é verdade? Não, não é bem assim. Na verdade, você vai utilizar a combinação de pipeline CICD junto com o GitOps. Deixa eu mostrar isso aqui para você. Deixa eu ilustrar aqui. Quando a gente fala em criação de pipelines, junto com o GitOps. Deixa eu mostrar isso aqui para você, deixa eu ilustrar aqui. Quando a gente fala em criação de pipelines, eu tenho aqui o dev, que vai desenvolver a aplicação, vai fazer aqui o commit para o meu repositório Git, certo? Eu vou ter aqui o meu repositório Git, deixa eu mudar aqui a cor, e a partir desse commit eu vou disparar aqui a minha pipeline de CI, certo?

**[00:50]** Vou rodar aqui a pipeline de CI, que vai fazer a minha integração contínua, vai pegar aqui o meu código novo, que eu acabei de gerar ali, código novo, que eu acabei de gerar ali, fazendo novas features, correções de bugs e por aí vai, e vou fazer ali toda a validação, toda a parte de teste, qualidade pra ver se tem algum problema e se eu posso criar uma nova versão se tá tudo certo, tiver tudo certo o que eu vou fazer? Vou criar aqui uma release e aí pode ser uma imagem docker pode ser, enfim vaicker, pode ser... Enfim, vai ser o entregável. Vou botar aqui, né? A minha release, certo? E agora, depois que eu crio a minha release, eu vou disparar a pipeline de CD.

**[01:38]** Deixa eu até copiar aqui, pra ficar mais fácil, e colocar aqui. Vou disparar a pipeline de CD. Utilizando essa release aqui que eu criei. Que aqui no nosso caso a gente vai utilizar uma imagem doc. E eu vou fazer aqui o deploy no Kubernetes. Certo? Eu vou vir aqui e vou fazer o deploy no Kubernetes. Certo? E... Opaa botei errado aqui kubernetes certo e o kubernetes ele vai pegar essa release aqui que vai ser a imagem docker e vai fazer aqui o deploy certo e dessa forma funciona beleza mas caso eu queira executar aqui o meu ambiente novamente, fazer esse novo deploy aqui ou fazer ali, garantir que constantemente eu vou ter uma verificação se o deploy está da forma que está ali no meu repositório, eu teria que ficar disparando essa pipeline aqui constantemente.

**[02:45]** E não é isso que eu quero fazer. Fora que, eu disse antes, todas as credenciais do Cluster Kubernetes, eles precisam estar aqui na minha ferramenta de pipeline, certo? Então, eu tenho essas desvantagens em relação à criação de pipeline em CICD, mas eu posso aplicar aqui também a minha prática de GitOps dentro do Kubernetes, utilizando aqui o meu agente, e aí eu posso pegar aqui, no caso aqui a gente vai utilizar o Argo CD como agente, então eu posso pegar aqui esse meu agente, colocar aqui junto com o Kubernetes certo? E ao invés da minha pipeline de CD fazer aqui a comunicação direta com o cluster Kubernetes para fazer o deploy e tudo mais, não, o que ele faz? Ele faz uma alteração aqui no repositório Git, com todas as informações de deploy, e a minha ferramenta aqui, o Argo CD, ele vai pegar esse código e aplicar aqui no Kubernetes, pegando aqui também a release, que no caso vai ser a minha imagem, e fazendo aqui o apply.

**[04:07]** Então percebe a diferença quando eu utilizo o GitOps? Eu não deixo de ter uma pipeline CICD, eu só vou fazer aqui uma alteração na minha pipeline, principalmente a de CID, para que ela ao invés de executar direto no ambiente a alteração da minha aplicação ou o que eu quero criar naquele momento, ele faça a alteração no repositório e o meu agente de GitOps pegue essas informações no repositório e aplique. Ele vai fazer essa consolidação constantemente, vai fazer o pool do código e aplicar verificando sempre que for necessário. Então eu com essa pequena alteração na pipeline já consigo implementar o GitOps.

**[04:54]** E é claro que eu tenho que ter a ferramenta que vai ser o agente de GitOps para isso. Mas quais ferramentas eu posso utilizar hoje, Fabrício? Quais ferramentas eu tenho hoje no mercado para implementar GitOps? A gente vai ver no próximo vídeo.

---

← [O que é GitOps](../m01-introducao-gitops/dp18-m01-a03-o-que-e-gitops.md) · [Ferramentas de GitOps](../m01-introducao-gitops/dp18-m01-a05-ferramentas-de-gitops.md) →
