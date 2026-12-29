---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 2
titulo: "Habilitando Sincronização Automática"
duracao: "12:18"
status: transcrita
conteudo_id: 1099
video_id: "0a5c57d1-c6ab-45fd-8651-b495d9b5c954"
temas: []
---

# Habilitando Sincronização Automática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Introdução](../m04-gerenciamento-de-sincronizacao/dp18-m04-a01-introducao.md) · [Atualização com Limpeza Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a03-atualizacao-com-limpeza-automatica.md) →

## Conteúdo

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: web-color
  namespace: argocd
spec:
  # Vamos definir aqui a fonte do manifesto
  source:
    # Repositório Git
    repoURL: https://github.com/fabricioveronez/web-color-deploy.git
    # Diretório
    path: k8s
    # Target revision
    targetRevision: HEAD
  # Agora vamos definir o ambiente que vai ser usado
  destination:
    namespace: web-color
    server: https://kubernetes.default.svc
  # Definindo o projeto (aqui vai ser o default)
  project: default
```

## Transcrição

**[00:00]** Bom, como eu disse no capítulo anterior, nós vimos como criar uma application como essa aqui, onde eu defino no Argo CD uma aplicação que vai ser sincronizada e criada no cluster Kubernetes. Eu vou definir o repositório, o diretório aqui, o caminho, e ele vai sempre ficar observando ali o diretório desse repositório para poder executar tudo que vai estar ali nesse diretório todos os manifestos que eu vou ter ali declarado ele vai criar ali no meu cluster kubernetes então esse aqui é o a mesma estrutura que a gente utilizou no outro capítulo então eu vou pegar aqui e vou executar ele aqui de novo. Então, kubectl apply menos f app.yaml Vai estar aí embaixo o yaml para você fazer a execução também.

**[00:57]** No caso, eu estou utilizando aqui o formato yaml mesmo. Não estou utilizando o realm, customize, nada disso. Estou utilizando aqui custo mais e nada disso utilizando aqui a forma mais simples e tô mapeando com repositório que eu acabei de fazer o fork no vídeo anterior e aqui eu tenho o meu depoimento e aqui o serviço da aplicação webcola então se eu vir aqui agora lá eu tenho já o meu projeto, eu já tenho aqui a minha application com a minha aplicação aqui fazendo a sincronização. Vai verificar ali o repositório, o diretório e sempre aplicar os manifestos. Mas esse processo agora, dessa forma que a gente fez até agora, é todo manual.

**[01:46]** Ou seja, se eu pegar aqui e alterar para green, botar aqui green e fazer o commit, o que vai acontecer? Eu alterei aqui o meu estado desejado, mas o meu estado corrente ainda não foi aplicado, porque ele não está fazendo a sincronização automática. Se eu vir aqui e dar um refresh, ele inclusive me dá um aviso, Out of Sync, o Sync Status, ele está como fora de sincronização. E para eu fazer a sincronização, aplicar a atualização ele tem que eu tenho que vir aqui né sim que e sincronize aí ele vai fazer o processo de sincronização e cara essa não é a forma mais eficiente de fazer a sincronização das minhas aplicações então agora aqui nesse momento eu quero te mostrar como fazer a sincronização de forma automática, fazer com que eu altere lá no meu repositório, eu altere lá no GitHub e ele sincronize aqui sem ter que fazer nada, sem ter aqui direto no manifesto e fazer a alteração na habitando aqui no manifesto ou eu posso fazer isso na interface primeiro eu quero te mostrar na interface eu vou vir aqui ó em details e eu tenho aqui ó enable auto-sync dessa forma se eu clicar aqui ó ele vai habilitar aqui pra mim é a

**[03:27]** sincronização automática talvez que esse prúnio esse self-help calma vamos passo a passo aqui dessa forma que ele já vai fazer a sincronização automática então se eu pegar aqui ó e fechar aqui e alterar o meu manifesto do green, botar aqui o blue, ele já vai fazer aqui a alteração. Vou fazer aqui o commit, beleza. E aí, se eu olhar aqui, ele já vai fazer a sincronização. Pô, Fabrício, mas deixa eu ver aqui. Aparentemente não mudou nada. Ele está aqui com o green ainda. Vamos dar uma olhada.

**[04:16]** O manifesto, deixa eu pegar aqui, ainda está com green. O que acontece? Esse processo de verificação do estado no repositório com o estado aqui no meu ambiente ele não é feito automaticamente o Argo CD ele vai fazer esse processo de 3 em 3 minutos, a cada 3 minutos ele vai lá no repositório verifica o estado desejado, o desired state lá no repositório e verifica se é o current state se é o estado corrente aqui do meu cluster que ele está gerenciando. Caso não seja, ele vai lá e aplica. Então, essa atualização não é feita automaticamente. Então, em algum momento aqui, ele vai fazer essa atualização para a gente.

**[05:04]** Para acelerar esse processo, eu posso vir aqui e fazer um refresh. Quando eu faço refresh aqui na tela, ele já verifica e faz automaticamente. Você vê que antes dessa atualização, dessa alteração que eu fiz, ele fazia que o refresh machucaava só o out of sync não fazia a sincronização tinha que vir aqui e fazer a sincronização então dessa forma aqui eu já tenho a sincronização automática simplesmente habilitando aqui no sim que pode ensinar interface no sync policy na interface. Eu vou desabilitar aqui de novo, vou dar um ok e eu vou agora fazer isso direto no manifesto.

**[05:50]** Para fazer no manifesto, eu preciso vir aqui no meu manifesto e junto aqui no spec, eu preciso adicionar o meu sim que pode-se certo assim dessa forma eu vou adicionar a política de sincronização eu vou botar aqui ó automated certo E aí deixo aqui vazio ele já entende que eu vou fazer aqui a sincronização automática, se eu executar aqui um apply ele já vai configurar e é a mesma coisa que eu fiz aqui na interface só que agora no manifesto está com o disable está aqui ainda com o prune resource e o self-help desabilitados, então aqui dessa forma eu também tenho a sincronização automática e eu precisar fazer a sincronização novamente, não vai ser automática porque ele faz uma sincronização apenas por commit.

**[07:12]** Eu teria que adicionar um commit lá no meu repositório para poder fazer a sincronização de novo. É importante você ficar de olho nisso, senão dá ruim. Várias vezes a gente espera fazer a sincronização e, putz, não está rolando Fabrício, putz, está errado. Calma, é porque ele faz uma sincronização só por commit. Então, agora eu vou fazer o seguinte, eu vou alterar aqui de novo, eu vou botar aqui do blue, eu vou botar o green, certo? Vou fazer aqui o commit e agora eu vou voltar aqui para interface e vou fazer o seguinte eu vou deixar aqui só a tela e a gente vai ver essa sincronização acontecendo aqui em tempo real eu vou esperar aqui vou cortar para o momento que ele vai fazer a sincronização para você ver acontecendo aí na tela.

**[08:05]** Então vamos lá. Pronto, aí você viu que ele fez a sincronização. Ele passou aquele período de 3 minutos, o Argo CD foi lá no repositório, viu o estado desejado, estava diferente e aí fez a atualização sem ter que fazer nada nesse processo então show de bola a gente conseguiu fazer aqui a sincronização automática mas beleza, a gente já viu que a sincronização funciona, mas e se eu tiver que fazer um rollback se eu tiver que voltar para a versão anterior porque deu um problema esse deploy aqui deu ruim na tinha algum bug ali e eu tenho que voltar a versão anterior funciona fazer ainda o roback funciona você pode vir aqui ó history e roback e fazer aqui o roback para versão anterior certo vamos ver aqui ó eu posso vir aqui certo vou pegar aqui a versão é a última versão e fazer aqui ó o rollback um ponto importante aqui é que quando eu faço o roback o auto-sync ele é desabilitado então enquanto você não habilitar novamente no alto sim que depois de fazer aqui o roubeck a sincronização não vai ser mais automática então aqui ó eu vou dar um ok ele vai voltar a versão anterior mas ele inclusive mostra para mim aqui ó ele tá out of sync inclusive Out of Sync Inclusive eu consigo Ver aqui e ver A diferença

**[09:47]** De versão aqui Da minha aplicação Qual é a diferença entre a versão Atual e a Versão que está lá No meu repositório Inclusive você consegue Ver isso sempre Você consegue ver aqui a diferença que ó indif o tempo todo você consegue ver a diferença do seu manifesto sempre que você precisar inclusive eu posso ver aqui agora fazer a sincronização beleza a diferença aqui na o DIF fica desabilitado. Então, caso você tenha que fazer um rollback, ou caso você esteja com a sincronização automática desabilitada, você tem que fazer de forma manual, o DIF fica habilitado aqui para você.

**[10:40]** Aí você consegue fazer a configuração. E se você olhar aqui também um ponto importante é que esse histórico aqui de alterações ele tem um limite de tamanho o default aqui é 10 mas você pode alterar isso no application também ó você pode vir aqui e junto aqui no seu application, você pode botar aqui o revision history history limit e aí colocar a quantidade que você quiser, eu por exemplo posso botar aqui 4 4 versões atualizo aqui, vou dar um apply ele vai configurar aqui para mim e aí agora se eu der um refresh aqui eu vou ter o meu a minha application e se eu vir aqui ó em history revision lá ó ele agora tem só quatro né armazenados a dica que eu te dou aqui é. Deixa o default.

**[11:45]** Porque se você colocar muito pouco aqui. Poucos históricos. Você não vai conseguir voltar uma versão lá atrás. Você vai ter que ir lá no Git. E fazer essa alteração direto no seu repositório. E se você colocar aqui muitos. Você vai acabar ocupando muito espaço, porque cada histórico aqui ele precisa de mais espaço para armazenar. Então, de uma forma geral, deixa aqui o histórico dessa forma, certo?

---

← [Introdução](../m04-gerenciamento-de-sincronizacao/dp18-m04-a01-introducao.md) · [Atualização com Limpeza Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a03-atualizacao-com-limpeza-automatica.md) →
