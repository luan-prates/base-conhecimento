---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 11
titulo: "Fazendo deploy com ArgoCD"
duracao: "08:59"
status: transcrita
conteudo_id: 9201
video_id: "6f5bd7c4-25ac-4567-adaf-d3f84dbbe8d6"
temas: []
---

# Fazendo deploy com ArgoCD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Instalando ArgoCD](../m02-na-pratica/f313-m02-a10-instalando-argocd.md) · [Fazendo RollBacks e visualizando Apps](../m02-na-pratica/f313-m02-a12-fazendo-rollbacks-e-visualizando-apps.md) →

## Transcrição

**[00:00]** Bom galera, vídeo anterior, a gente instalou aqui o Argo, todo bonitão aqui pra gente, legal? Agora o nosso objetivo vai ser fazer o que? Instalar a nossa aplicação e fazer com que o Argo fique o nosso agente aqui, tá? Então esse cara aqui ó, é o nosso Argo, e o Argo fica ali no repositório, toda vez que teve mudança, ele aplica no nosso cluster, legal? Então vamos lá, como que eu faço pra criar uma aplicação? Posso clicar aqui, eu posso clicar aqui, e eu vou colocar aqui, o nome da nossa aplicação é o GoServer, aqui pra gente, tá? Qual o project name default aqui?

**[00:47]** Porque ele tá pegando no nosso próprio cluster, eu posso cadastrar inclusive outros clusters no mesmo Argo, e ele gerencia vários clusters também, tá? Uma outra coisa interessante, e que você tem que prestar muita atenção é aqui ó, esse sync policy, ele muda completamente, ele muda tudo, o que que isso significa galera? Significa que se eu colocar manual, o Argo ele vai me avisar que o que tá no repositório Git é diferente do que tá no meu cluster, mas ele não vai fazer nada, e daí eu vou lá manualmente e sincronizo, ou eu posso deixar automático e só de subir ele já muda direto no servidor, normalmente tá galera, a gente deixa manual só pro Dev poder acompanhar o processo de deploy, mas de forma geral depende muito de como roda a sua equipe aí, tá?

**[01:44]** Então vou deixar manual inclusive pra gente perceber quando teve alguma alteração, agora aqui a gente vai ter que colocar o repositório Git nosso, tá? Então vou copiar aqui pra gente, vou colar o repositório Git, e aqui ele já percebeu né, no head, e ele já percebeu aqui no path, no path ele já se tocou que existe uma pasta K8s, e essa K8s tem o manifesto do Kubernetes, tá? Agora qual o destination no meu próprio cluster, lembra, eu posso ter vários clusters cadastrados no Argo, nesse caso a gente tá usando o cluster local, qual o namespace, eu vou deixar no default mesmo pra ele fazer o deploy, e daí, olha só que muito louco, ele mesmo já se tocou que a gente tá usando o Customize, ele permite a gente usar Realm, Customize, outros plugins, mas ele se tocou do Customize quando eu coloquei a pasta K8s, por quê?

**[02:51]** Porque ele viu que eu tenho um arquivo do Customize lá dentro, legal? E agora galera, tá? Vou dar um create, opa, ah, tem que ser minúscula essa parada aqui, se eu não me engano, prontinho, dei um create, e agora galera, olha só de cara, só pra você conseguir prestar atenção como é que funciona isso aqui, o GoServer aqui, ele já percebeu duas coisas, que a minha aplicação tá degradada, ou seja, não tá funcionando direito, porque ele consegue olhar lá no Kubernetes, como é que tá o saúde dessa aplicação, se o deployment tá funcionando e tal, e outra coisa que de cara ele consegue mostrar pra mim, que ele tá out of sync, o que significa?

**[03:48]** Que o que tá no Git, não é o que tá no cluster, tá? Então eu vou entrar aqui na aplicação, e olha isso galera, que beleza é a gente conseguir ver esses tipos de coisa, basicamente ele fala, a sua aplicação é essa, a sua aplicação ela tem um service, esse service tá tudo ok, legal, e esse service aqui, ele vai gerar os endpoints aqui pra ele trabalhar, beleza, outra coisa que a sua aplicação tem aqui é um deployment, esse deployment gera um replica set, e esse replica set gera um pod, mas esse pod não tá funcionando, se eu clicar aqui nesse pod, eu consigo ver todos os logs, e ele tá falando, ó, eu tô falhando em tentar pegar a imagem, e não tá conseguindo, e eu consigo ver todos os eventos que tá acontecendo naquele pod, então pra conseguir administrar tudo isso, fica muito, mas muito melhor, legal, agora o lance é o seguinte, de cara ele fica falando, olha, você tá out of sync, porque o que tá no repositório é diferente do que tá no cluster, lembra aquela história, o repositório é a fonte única da verdade, então agora eu vou clicar em sync, ele vai falar, você quer sincronizar mesmo?

**[05:10]** Quer? Então vou dar um synchronize, e agora olha só, ele tá baixando a imagem, baixou tudo e pum, tá funcionando e tá falando que a aplicação agora tá saudável, que eu tenho o pod e que eu tenho tudo mais. Vamos fazer mais uma modificação na nossa aplicação agora, somente pra ver como é que fica? Vamos lá, ó, eu vou chegar na minha aplicação agora, tá, a minha main.go, e eu vou colocar assim ó, hello argo, aqui pra mim, vou salvar, o git é de ponto, git commit-m, eu vou colocar assim, é, mudando para hello argo, vou dar um git push origin main, e o que que vai acontecer?

**[06:05]** Agora, o meu GitHub, ele vai iniciar esse meu processo nas minhas actions, tá, e vai fazer o que? Simplesmente mudar, ele vai fazer o push e vai mudar o meu arquivo do Customize, com aquela linha da nova versão, apenas isso, o meu GitHub Actions não tá, nem sabe que existe um cluster Kubernetes, o mais legal de tudo isso também, galera, sabe o que que é? É que às vezes você quer ter vários clusters rodando, entendeu? E às vezes você tem um cluster de homologação, você tem um cluster de produção e tudo mais, então o que que você faz? Você pede pra esses clusters, através de um argo, ficar olhando, e daí eles se atualizam, entendeu?

**[06:54]** Então fica muito mais tranquilo pra gente conseguir trabalhar. Vamos ver aqui, ele tá fazendo o build e vai dar um push na imagem, vamos aguardar mais um pouquinho, tá fazendo o setup do Customize, tá dando um push, e prontinho, acabou. O que que vai acontecer agora aqui, galera? Se a gente olhar, foi feita uma alteração nesse arquivo aqui, 14 segundos atrás, que mudou essa versão. Então se a gente olhar aqui no Docker Hub, tá um 294, vou dar um atualizar, vai aparecer essa minha outra versão, 55, aqui pra mim, legal?

**[07:47]** Então não tem nada a ver isso com Kubernetes, vocês concordam? Eu só subi uma imagem e alterei uma linha do meu Customize. E agora, o que que eu vou fazer? Eu vou aqui, e de tempos em tempos, eu acho que a cada 5 minutos, se eu não me engano, o nosso argo, ele vai lá e acessa o repositório Git pra ver se teve alguma alteração. Obviamente que eu não quero esperar 5 minutos, então eu só dou um refresh aqui, e ó, ele já mostrou aqui pra mim, que tá out of sync, legal? Então por quê? Porque ele já percebeu que tá out of sync, então o que que eu vou fazer agora?

**[08:34]** Eu vou dar um sync, vou dar um synchronize, e prontinho. Já era galera, eu consigo já trabalhar com esse cara, e tô feliz e contente, já tem uma outra alteração, legal? Próximo vídeo, eu quero falar mais alguns detalhes sobre o argo aqui com você, beleza? Um grande abraço e até mais.

---

← [Instalando ArgoCD](../m02-na-pratica/f313-m02-a10-instalando-argocd.md) · [Fazendo RollBacks e visualizando Apps](../m02-na-pratica/f313-m02-a12-fazendo-rollbacks-e-visualizando-apps.md) →
