---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 10
titulo: "Instalando ArgoCD"
duracao: "05:55"
status: transcrita
conteudo_id: 9200
video_id: "61aba12a-7ed6-4dbe-a7ac-4544532e5f8d"
temas: []
---

# Instalando ArgoCD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Finalizando fluxo de CD](../m02-na-pratica/f313-m02-a09-finalizando-fluxo-de-cd.md) · [Fazendo deploy com ArgoCD](../m02-na-pratica/f313-m02-a11-fazendo-deploy-com-argocd.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente finalizou o nosso processo de CD, então olha só que muito louco galera, a gente só subiu uma imagem e a gente fez um commit mudando a versão aqui. Simples assim galera, inclusive se eu der um git pull aqui, a gente vai ver, a gente vai ver, opa, git pull origin main, a gente vai ver essa imagem, essa tag ficar mudando. Por isso que muitas vezes, somente um aviso, o que eu prefiro fazer é, aqui na empresa nós temos um repositório git com todos os manifestos do kubernetes, tudo fica num repositório só.

**[00:51]** E daí quando a gente trabalha com GitOps, o que a gente faz? Aqui no processo de CD, a gente dá um commit, mas a gente dá um commit nesse repositório do kubernetes, onde tem todos os, como se diz, onde tem todos os manifestos e daí não fica tendo novo commit no repositório do código, então a gente separa código de manifesto, é somente uma observação aí para vocês, beleza? Agora o que nós vamos fazer, vamos lá, nós precisamos instalar o Argo, então vamos lá, eu vou colocar aqui, Argo CD, e eu quero pegar esse camarada aqui, Argo CD, esse aqui é o projeto do Argo, galera, o Argo CD basicamente é uma ferramenta que vai ficar lendo o nosso repositório, e se tiver alguma mudança, ele mostra para a gente e vai fazer a sincronização.

**[01:58]** É bem legal, sabe por quê? Porque você consegue dar essa ferramenta para os desenvolvedores utilizarem, e daí o que acontece? Os desenvolvedores veem os deploys acontecendo e eles mesmos conseguem fazer o rollback, por exemplo, legal? Então é bem legal mesmo como que a gente começa a utilizar. Como que a gente vai instalar esse cara? Galera, instalação do Argo até agora, basicamente é isso aqui, você cria o namespace e roda o manifesto dele, ele faz tudo automaticamente para você. Uma diferença só, se você for trabalhar com sem UI, etc, você consegue trabalhar ele aqui.

**[02:48]** Se você for olhar também na documentação a fundo do Argo, você vai ver que dá para fazer outras configurações nele, criando manifestos, inclusive parte de senha, um monte de coisa desse tipo, ele trabalha dessa forma. Então o que a gente vai fazer aqui? Eu vou clicar aqui para a gente fazer a instalação do Argo no meu cluster Kubernetes que está na minha máquina, no meu kind, mas não muda nada se você estiver no EKS, AKS, GKE, digital OSHA, não interessa. Então eu vou rodar aqui e ele está aplicando todos os repositórios do Argo agora aqui para mim. Legal? Então agora, se eu for olhar, tenho que esperar ele subir um pouco né, kubectl getall-nargo, está vendo?

**[03:41]** Ele está subindo tudo o que é Argo aqui para a gente, somente para você ver. Ele está subindo e daqui a pouco está tudo de pé. Maravilha? Qual que é o outro passo que você vai ter que dar no Argo aqui? Você pode ter até um client do Argo que você consegue rodar comandos direto para ele. Dá para você fazer isso, mas normalmente eu não faço. Então o que você pode fazer? Você pode configurar ele como um load balancer normal, você cria um service e bota ele como load balancer, ou você pode trabalhar com um port forward nele também. Como que eu faço o login no Argo CD?

**[04:28]** Então essa é uma outra coisa, você precisa ter uma senha para acessar esse cara, obviamente. Então o que você vai fazer? Você vai copiar esse cara aqui e ele vai trazer a senha do Argo para você. Está aqui a senha do nosso Argo. Legal? E agora o que eu vou fazer? Eu vou rodar o Argo para subir em port forward aqui no nosso Kubernetes. Então agora sim, a gente está aqui com o Argo rodando aqui na porta 8080 e vou já copiar essa senha. E agora vamos lá galera, localhost 8080.

**[05:16]** O Argo não está seguro, não tem o SSL na minha máquina, vou dar um continue. E está aqui meu povo, olha só que bonitão o Argo CD rodando aqui na nossa máquina. Vou dar um admin, vou colar aquela senha e vou cair aqui galera. Show de bola? E aí no próximo vídeo, o que nós vamos fazer? Nós vamos fazer a configuração daquela nossa aplicação. Toda vez que a gente mudar, o Argo vai preparar e vai verificar tudo aqui pra gente. Fechou? Um grande abraço e até mais.

---

← [Finalizando fluxo de CD](../m02-na-pratica/f313-m02-a09-finalizando-fluxo-de-cd.md) · [Fazendo deploy com ArgoCD](../m02-na-pratica/f313-m02-a11-fazendo-deploy-com-argocd.md) →
