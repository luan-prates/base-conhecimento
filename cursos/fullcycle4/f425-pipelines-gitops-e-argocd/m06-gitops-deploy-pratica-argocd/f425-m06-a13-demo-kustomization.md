---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 13
titulo: "Demo Kustomization"
duracao: "07:22"
status: transcrita
conteudo_id: 18972
video_id: "27e78ea0-0c3b-4958-8532-0027afc09bb6"
temas: []
---

# Demo Kustomization

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Overlay](../m06-gitops-deploy-pratica-argocd/f425-m06-a12-overlay.md) · [Introdução](../m07-rollback-recuperacao-deploy/f425-m07-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, agora a parte prática, né? A gente vai colocar aqui as configurações do Customize pra gente poder fazer a nossa distinção por ambientes, né? Ou seja, a gente vai dar a capacidade do Argo agora de ter configurações múltiplas para diferentes tipos de ambiente. Então, pra fazer isso, a gente vai precisar criar uma nova pasta chamada Base. E nesta pasta Base, eu vou... mover os nossos arquivos aqui, deployment e service, para dentro dela. Bom, esses manifests aqui a gente pode deletar, porque eles não vão mais fazer parte aqui dessa nossa nova estrutura. E também, na mesma estrutura de base, a gente vai criar o nosso arquivo chamado overlays.

**[00:54]** E aqui dentro de overlays, a gente vai ter o nosso customization.yml, tanto aqui quanto aqui dentro da nossa base. E aqui é onde a gente vai declarar o nosso API version, o tipo do nosso manifesto, que aqui no caso vai ser o customization, e também os resources que são a base das nossas configurações. No nosso caso, os arquivos de deployment e service. Bom, agora que a gente criou o nosso customization, aqui dentro da pasta de overlays, a gente vai criar mais um diretório chamado prod e outro diretório também no mesmo nível, que a gente vai chamar de staging.

**[01:52]** E dentro deles dois, cada um deles vai ter um arquivo de customização, que a gente vai mover para dentro deles. E cada arquivo... vai ter a sua referência para ser aplicado no seu cluster. Bom, e aqui dentro do nosso arquivo customization de projeto, quais informações que a gente vai adicionar, né? Aqui a gente vai colocar as informações que a gente já viu lá nos slides, referenciando aonde que ele vai buscar primeiramente. A base das configurações, então aqui no resources a gente está apontando para o nosso diretório base, as réplicas aqui são as informações que a gente quer atualizar para dentro desse nosso servidor de produção.

**[02:43]** Então, aqui no nosso caso, eu vou deixar aqui com cinco pods, ou seja, ele vai ter cinco pods lá executando ao mesmo tempo. E aqui... a gente vai colocar na propriedade, na nossa imagem, a versão da imagem que eu quero utilizar. Bom, e aqui nas imagens, a gente vai colocar o nome da imagem que eu quero buscar e a versão da imagem, a tag da imagem que eu quero utilizar aqui. No caso, a gente não vai deixar como latest, porque se a gente deixa como latest, o nosso repositório não é atualizado. Ou seja, o propósito do Argo é sempre que há uma atualização, dentro do nosso repositório, ele atualiza o nosso cluster de acordo com aquela atualização.

**[03:35]** Agora vamos imaginar, se a gente deixa aqui a tag como latest, então mesmo depois de a gente atualizar a nossa aplicação, lá que a gente adicionou uma nova feature, ou corrigiu algum bug, mudou a versão da nossa aplicação, mesmo depois dela gerar uma nova imagem, gerar uma versão da nova imagem, gerando uma nova tag, o novo identificador dela para uma nova versão, ela não vai ser atualizada aqui no nosso servidor, porque esse parâmetro não foi atualizado. Sendo que se ele não foi atualizado, não faz sentido o Argo ir lá e recuperar uma nova versão dessa informação. Então, aqui a gente vai deixar sempre com uma tag e a tag que a gente quer utilizar em produção. Agora eu vou atualizar todas essas informações lá para o nosso Git.

**[04:25]** Vou dar um git status. Então ele fala que teve alguns arquivos que foram deletados e outros que foram adicionados. Então vou dar um git add ponto para ele adicionar todas as modificações e um git commit com a descrição config customization. Esqueci de passar o parâmetro aqui do commit, menos m. Menos m, git customization. Pronto. E aqui o Git Push para enviar as nossas informações lá para o nosso GitHub, para o nosso repositório. E agora que a gente comitou as informações, vamos ver elas sendo atualizadas lá dentro do nosso servidor Argo. Bom, aqui está o nosso servidor Argo.

**[05:14]** A gente atualizou o nosso repositório, mas o AutoSync está habilitado, mas ainda não subiu nenhuma pod. E por que isso aconteceu? Bom... A gente mudou a estrutura de pastas lá do nosso repositório, do nosso arquivo de configuração. Aqui, agora, ele não está mais apontando para o diretório manifests. Aqui ele tem o diretório base e overlays. Ou seja, aqui ele não tem mais a referência das alterações. Então, o que a gente precisa fazer? A gente vai alterar as nossas configurações aqui do... nosso application. Então a gente vai colocar aqui o caminho do arquivo, o caminho das configurações, o caminho do manifesto que a gente quer que ele utilize como base, que ele recupere. Então a gente continua enxergando o mesmo repositório, que é o demo .app .config, continua vendo a versão principal, que é a nossa branch, a nossa main, só que aqui o path vai ser overlays .prod, ou seja, ele vai buscar lá dentro dos nossos overlays a pasta referente à prod, que é esse diretório aqui que a gente criou.

**[06:35]** E a gente vai aplicar essas configurações no nosso Argo. Bom, foi configurado. E agora a gente vai dar um refresh aqui. Aqui ele está falando que customization .eml. Deixa eu ver o nome do nosso arquivo, se ele está certo. Customization. Overlays, Prod, Customization e ML.

---

← [Overlay](../m06-gitops-deploy-pratica-argocd/f425-m06-a12-overlay.md) · [Introdução](../m07-rollback-recuperacao-deploy/f425-m07-a01-introducao.md) →
