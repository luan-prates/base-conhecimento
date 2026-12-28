---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 9
titulo: "Finalizando fluxo de CD"
duracao: "04:21"
status: transcrita
conteudo_id: 9199
video_id: "c3bd8dd9-acb6-4f72-bd0c-b4a4082bc6d4"
temas: []
---

# Finalizando fluxo de CD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Criando fluxo de CD](../m02-na-pratica/f313-m02-a08-criando-fluxo-de-cd.md) · [Instalando ArgoCD](../m02-na-pratica/f313-m02-a10-instalando-argocd.md) →

## Transcrição

**[00:00]** Bom pessoal, o vídeo anterior ele ficou meio longo né, mas a gente teve esse problema aqui com o nosso Github né, basicamente aqui galera é github.token ou token github tá, então vamos fazer esse ajuste aqui somente pra dar certinho, se não me engano é github underline token, se não rolar a gente coloca o github.token tá, mas vamos lá, então eu vou dar um githead.gitcommit-m eu vou colocar ajustando token, git push origin main, vamos subir esse cara agora aqui em cima e vamos ver se essa parada vai funcionar, vamos clicar em actions, aqui pra gente, vamos ver esse cara funcionando tá, novamente como eu falei pra você, a parte mais importante de tudo é a gente mudar o arquivo do Customize e subir a imagem, a imagem já estava subindo então a gente não estava tendo nenhum problema aí e o outro ponto na real mesmo é fazer alteração do Customize, se a gente conseguir alterar o Customize nós estamos felizes da vida tá, bom pra ajudar nesse momento a imagem aqui do Github ele tá, a imagem não, a action do Github tá demorando pra iniciar ó, tá vendo ela tá killed aqui, ou seja, às vezes ela não tá com disponibilidade de máquina, então a gente tem que acabar esperando um pouquinho aqui, legal? Enquanto ela espera, o que que eu quero fazer

**[01:46]** aqui tá, eu quero pegar esses arquivos que eu tenho aqui do Kubernetes e aplicar no meu Kubernetes local tá, então eu vou dar um kubectl apply-fk8s e vou dar um enter aqui somente pra gente ver essas imagens sendo aplicadas, obviamente né do Customize não vai dar pra aplicar no Kubernetes, mas se a gente olhar o kubectl get deploy, a gente tem um deploy rodando né, obviamente né a imagem não é essa, então ele não vai subir nenhum pod né, isso a gente já estava sabendo, e a outra coisa é kubectl get services e a gente tem aqui ó, o go-server-service aqui também pra gente na porta 8080, por que que nós temos que pensar nesse cara aqui tá, porque o lance é o seguinte galera, toda vez que nós formos trabalhar o nosso cluster já vai ter que estar de pé né, com aquele agente olhando exatamente essa imagem, vamos ver se o GitHub já voltou, e deu build aqui galera, deu build, então aparentemente deu certo, vamos olhar aqui no histórico, ó o último histórico que a gente teve foi a actions do GitHub dando um bump docker version aqui pra gente tá, então se eu olhar agora no k8s for em optimized, tá vendo que teve uma alteração, e ó a new tag pegou a nova versão tá, então olha só é

**[03:29]** 19274, se a gente for aqui no docker hub e der um atualizar nas imagens, olha aqui ó 19274, então tá batendo exatamente com o que a gente tava querendo tá, deixa só ver se ele não estartou não estartou, então estamos felizes galera, então olha só o nosso objetivo daqui pra frente vai ser simplesmente o que? Trabalhar com o nosso Argo CD, a gente vai instalar o Argo tá, no nosso cluster Kubernetes, e instalando o Argo nós vamos configurá-lo para ele acessar esse repositório e voltar a nossa aplicação no ar todas as vezes, fechou? Então é isso galera, próximo vídeo vamos partir aí para o nosso Argo, um grande abraço e até mais!

---

← [Criando fluxo de CD](../m02-na-pratica/f313-m02-a08-criando-fluxo-de-cd.md) · [Instalando ArgoCD](../m02-na-pratica/f313-m02-a10-instalando-argocd.md) →
