---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 5
titulo: "Get Pods"
duracao: "08:27"
status: transcrita
conteudo_id: 18964
video_id: "be2d0502-07ec-4ece-848d-2c08a4f7c411"
temas: []
---

# Get Pods

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Argo CD Install](../m06-gitops-deploy-pratica-argocd/f425-m06-a04-argo-cd-install.md) · [Get Secret Access UI](../m06-gitops-deploy-pratica-argocd/f425-m06-a06-get-secret-access-ui.md) →

## Transcrição

**[00:00]** Agora voltando aqui para a tela do nosso terminal, a gente vai verificar se está tudo rodando com sucesso aqui no nosso Argo CD. Então a gente vai fazer um comando kubectl, ou seja, a gente vai recuperar quais são os pods do nosso namespace Argo CD, como que elas estão executando. E para isso eu passo o parâmetro "-w", se eu quiser que essa atualização, o status... Do estado de cada pod. Seja atualizado em tempo real. Então eu executo aqui. E aqui. Estão todas executando. Uma que parou de funcionar. Mas no geral, todas as outras já estão executando com sucesso.

**[00:45]** Só a nossa Application Controller aqui. Uma segunda pod parou de funcionar. Mas daqui a pouco a gente vê o porquê. Que ela não está funcionando. Mas no geral aqui. Estão todas funcionando. A gente tem o nosso repo server, Tem o Redis, tem o Argo CD Server aqui. Então, os principais componentes que a gente tem, eles já estão executando. Tem a nossa Application Controller na versão 0, que está com o Status Running. O nosso Dex Server que a gente comentou, Notifications Controller, Redis, Repo Server. E os servidores já estão executando. Bom, já que eles já estão executando, agora a gente vai pegar... Para acessar o nosso servidor, para a gente acessar a nossa interface web, a gente precisa recuperar a senha que foi criada aqui dentro do nosso, durante a instalação do nosso Argo.

**[01:40]** E como que a gente faz para acessar a nossa interface gráfica? Bom, para isso a gente precisa de um usuário e senha. O usuário é admin, porém a senha, o Argo já cria um arquivo de secrets, com uma senha padrão para a gente poder utilizar. E para recuperar essa senha, a gente vai utilizar o comando abaixo. kubectl, no namespace argocd, recuperando a secret, argocd-initial-admin-secret, é um arquivo padrão que ele cria com a nossa senha. Então ele vai aqui na nossa secret e pega apenas o campo password. E esse campo password, ele vem... E decodifica no base64. Então a gente vai executar esse comando.

**[02:28]** Ele vai mostrar qual é a senha para a gente. Guarda essa senha. Depois que a gente guardou a senha, agora a gente vai acessar a interface web. Só que essa interface, só que essa interface web. Ela ainda não está acessível da minha máquina local. Porque o Argo CD. Ele está rodando. internamente dentro do cluster. E o que está dentro do cluster ainda não está acessível para o mundo de fora. Ou seja, ele está seguro aqui dentro. E para a gente poder acessar ele, a gente vai ter que criar um túnel conectando a porta da minha máquina à porta do Argo que está dentro do cluster. E para isso, a gente vai usar o comando kubectl port-forward onde a gente vai passar o nome aqui do nosso server.

**[03:21]** Argo CD Server, ou seja, esse carinha aqui, Essa pod aqui é o que a gente vai expor para ser acessado. E o túnel vai estar conectando a nossa porta da máquina 8080 para a porta 443 da nossa pod. E a gente vai executar. Bom, e aqui ele começa a executar o nosso forward. Então a gente vem aqui no nosso navegador, acessa localhost:8080 e dá um enter. Agora que a gente expôs a nossa porta, a porta da nossa máquina para a porta que está dentro do cluster, a gente vai no nosso navegador, digita localhost:8080 e aperta o enter. Aqui, nesse momento, ele vai habilitar para a gente a tela de login.

**[04:10]** E aqui a gente vai usar a senha que a gente recuperou daqui, do nosso comando get secret. Então a gente vai usar admin. E vai botar a nossa senha. E aqui a gente fez o login dentro da nossa interface web no nosso Argo. Ou seja, a gente já tem lá a nossa ferramenta sendo executada dentro do servidor. E agora, depois que a gente fez o login aqui dentro do nosso Argo CD, a gente tem aqui a nossa interface. Bom, depois que a gente faz o login, essa é a nossa tela inicial. E aqui não tem nenhuma aplicação. E faz sentido, porque a gente ainda não conectou. E faz sentido, porque a gente ainda não conectou nenhuma aplicação.

**[04:57]** A gente não pegou o nosso repositório lá, onde vai buscar a nossa app para fazer o deploy aqui. Não, ele ainda está vazio. Mas um ponto importante daqui para frente, que a gente vai começar a caminhar e vai começar a ver muito, é entender dois conceitos importantes. O primeiro conceito é o sync status. Ou seja, ele responde uma pergunta crucial para a gente. ele responde para a gente, o cluster está igual ao Git? Ou seja, ele está constantemente verificando se aquilo que está aqui, que está rodando, se o nosso estado da nossa aplicação, se as configurações, da forma que ela está sendo executada, está igual ao Git.

**[05:43]** E esses estados podem ser Synced, quando bate, Out of Sync, quando tem a divergência, E ele pode ter basicamente dois estados. Synced, que é quando ele está sincronizado, ou Out of Sync, que é quando diverge o status da aplicação com o status do nosso cluster. E os dois estados podem ser o Synced ou Out of Sync. O sync é o... É o que está mais claro, ou seja, ele está sincronizado. E Out of Sync é quando ele encontra alguma divergência entre o Git e o nosso servidor.

**[06:36]** E o outro conceito, o outro ponto importante, é o healthy status. E ele vai responder para a gente se a aplicação está saudável. E os status que ele pode ter, podem ser healthy, degraded e mais alguns outros. São duas perguntas diferentes. A primeira pergunta é se o nosso servidor está em conformidade com aquilo que tem no Git. E a segunda pergunta é se ele está em conformidade, mas ele está funcionando bem. Onde, por exemplo, a gente pode fazer um novo commit, uma nova alteração, onde ela vai estar de acordo com aquilo que está no Git. Porém, por algum motivo, por algum bug ou algum erro da aplicação, ela não está healthy.

**[07:25]** Então é importante a gente guardar esses dois pontos e entender as diferenças dele. Ou seja, sync é sobre verificar se está em conformidade com o Git. E healthy é sobre estar bem, é sobre estar funcional. E agora que a gente pegou, já configurou o nosso Argo, está rodando, está sendo acessível, a gente vai fazer o nosso Argo e lá no repositório... e buscar as informações da nossa aplicação para fazer o deploy aqui. Agora, com esses dois conceitos que vão acompanhar a gente para o restante do treinamento, a gente vai partir para a próxima etapa, que é a gente vai criar um manifesto, ou seja, um arquivo responsável por recuperar as informações de qual aplicação eu quero que o nosso Argo comece a buscar.

**[08:17]** Ou seja, a gente vai configurar o arquivo que faz o pull no Git. e a instalação aqui no nosso servidor. Vamos para o próximo passo?

---

← [Argo CD Install](../m06-gitops-deploy-pratica-argocd/f425-m06-a04-argo-cd-install.md) · [Get Secret Access UI](../m06-gitops-deploy-pratica-argocd/f425-m06-a06-get-secret-access-ui.md) →
