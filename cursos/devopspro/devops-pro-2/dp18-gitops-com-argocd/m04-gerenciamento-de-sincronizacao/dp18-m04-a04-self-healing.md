---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 4
titulo: "Self-Healing"
duracao: "07:42"
status: transcrita
conteudo_id: 1101
video_id: "2d0c6994-d2d1-404d-b868-5f0fa609a7cc"
temas: []
---

# Self-Healing

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Atualização com Limpeza Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a03-atualizacao-com-limpeza-automatica.md) · [Ignorando Parâmetros](../m04-gerenciamento-de-sincronizacao/dp18-m04-a05-ignorando-parametros.md) →

## Transcrição

**[00:00]** Legal, então agora você sabe como fazer a sincronização do seu repositório com o ambiente aqui automaticamente no Argo CD. Periodicamente, a cada 3 minutos, ele vai máquina e vou fazer aqui a alteração direto aqui no meu cluster kubernetes eu vou fazer aqui a execução do arquivo de deployment que tá lá no repositório git aqui na mão direto do da minha máquina local com cubicetel deixa eu até dar uma olhada aqui eu tô rodando esse cara agora deixa eu ver aqui qual é o o pós já estou rodando aqui o green e eu vou fazer aqui o seguinte então agora eu vou vir aqui e vou utilizar o blue eu vou fazer até pior eu vou botar aqui é não vou botar aqui o blue mesmo senão vai dar erro lá na hora de criar não vai achar imagem vamos deixar e fazer a alteração ou então eu vou fazer aqui o seguinte né deixa eu pegar aqui e além de colocar o Blue eu vou aumentar o número de réplicas vamos botar aqui réplicas como 10 dessa forma aqui e aí eu vou vir aqui cubctl apply-f deployment e aplicar Opa faz certo que dá

**[01:52]** certo né no caso aqui eu vou deletar certo e eu vou aplicar novamente só que no namespace correto que é o web deixa eu ver aqui qual é web color né esse carinha aqui vamos ver o que que vai acontecer o que que eu fiz aqui eu mudei né o o meu deployment o meu manifesto em relação ao que tá lá no repositório Git em relação ao que está lá no repositório Git, em relação ao estado que eu desejo que o Argo CD monte para mim. Eu fiz essa alteração aqui direto da minha máquina, via kubectl. Ah, Fabrício, mas o ideal é que isso não aconteça, que tenha controle de acesso.

**[02:41]** Sim, mas isso pode acontecer. O que acontece aqui no nosso ambiente? Se você der uma olhada, o que vai acontecer aqui? Ele sincronizou, já tinha feito a sincronização, eu alterei e aí ele fala aqui out of sync. Eu estou com o meu ambiente não sincronizado, fora de sincronização com o repositório. E eu falei lá atrás que a sincronizado, fora de sincronização com o repositório. E eu falei lá atrás que a sincronização automática, ela só é feita uma vez por commit. E eu já fiz aqui a sincronização desse commit. Para eu poder voltar ao estado original, eu teria que executar um outro commit, criar um outro commit, para fazer aqui a alteração, para alterar aqui o estado do meu ambiente e sincronizar novamente.

**[03:36]** Mas tem um ponto aqui muito importante, eu posso habilitar na minha application aqui, em details, eu posso habilitar o que o selfie real o selfie real ele garante que caso seja feita uma alteração fora do repositório alguém manualmente altere aqui o estado do meu objeto na o as. Dos meus recursos. Definidos aqui na application. O Argo CD. Ele já faça a verificação. Com o repositório. E aplique o estado desejado. Baseado no repositório. Então dessa forma. Habilitando aqui o self-rel. Eu garanto.

**[04:21]** Que mesmo que alguém. Faça alteração fora do cluster Kubernetes, o próprio Argo, ele faça com que o estado do repositório seja realmente o desejado e ele volte ao estado. Não importa quantas vezes eu executar aqui agora o kubectl apply, aqui ele vai voltar, ele vai alterar o estado, que beleza, eu executei o apply, mas ele rapidinho vai lá e reverte isso para mim. Então, habilitar o self-heal garante que o Argo CD vai sempre garantir que o estado do repositório seja a fonte única de verdade. Então, se você fizer alguma alteração manual, ele vai fazer o rollback para o estado do repositório.

**[05:13]** Eu fiz aqui, ele está voltando já tudo para exatamente o que está no repositório. Se eu executar aqui de novo, ele vai fazer aqui a mesma coisa. E aí, como é que você faz para habilitar isso? tem aqui no detail, em self-help onde você habilita ou desabilita eu vou aqui deixar desabilitado de novo, ou você pode vir aqui no seu application, no manifesto da application e colocar aqui, self help na application no manifesto da application e colocar aqui ó selfie real Opa selfie real E aí eu boto aqui verdadeiro aplico ele vai fazer aqui a alteração para mim eu já tá aqui como Disable, ele está desabilitado Se eu vir aqui Opa Aqui, ó Ele agora vai manter Vai manter o que eu alterei E se eu vir aqui agora Kubectl Apply Menos F App Ele vai configurar aqui, ó Configurou Agora ele vai sincronizar de novo detail se eu vir aqui cadê aí ó já tá como dizer e vou aqui então o prune ele permite que você que ou melhor que o argo ele exclua os recursos que ficaram órfãos que não tem mais referência no na fonte de verdade nos manifestos e o self real ele garante que caso alguém faça alteração nos recursos que fazem parte aqui da

**[06:56]** application fora do repositório ele garante que esse estado vai ser consolidado com o repositório. E você pode habilitar ele tanto aqui, no Sync Policy, na interface, ou adicionando aqui, simplesmente, o self-help no Sync Policy Automated. Eu, Fabrício, eu gosto de deixar esse cara habilitado, porque quando eu trabalho com GitOps e trabalho com Argo CD, eu utilizo realmente a abordagem de que a fonte única de verdade é o meu repositório. Então isso aqui garante realmente que isso vai acontecer. Então a dica que eu dou é, deixa esse cara habilitado.

---

← [Atualização com Limpeza Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a03-atualizacao-com-limpeza-automatica.md) · [Ignorando Parâmetros](../m04-gerenciamento-de-sincronizacao/dp18-m04-a05-ignorando-parametros.md) →
