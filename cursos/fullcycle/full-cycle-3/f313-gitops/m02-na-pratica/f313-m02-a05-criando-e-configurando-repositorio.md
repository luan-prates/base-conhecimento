---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 5
titulo: "Criando e configurando repositório"
duracao: "05:35"
status: transcrita
conteudo_id: 9195
video_id: "1ebef875-299e-47b6-85dc-19c9c55d9f52"
temas: []
---

# Criando e configurando repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Criando fluxo de geração de imagem](../m02-na-pratica/f313-m02-a04-criando-fluxo-de-geracao-de-imagem.md) · [Criando manifesto Kubernetes](../m02-na-pratica/f313-m02-a06-criando-manifesto-kubernetes.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior nós criamos toda essa pegada aqui e agora o que eu vou fazer? Eu vou entrar no github.com e eu quero criar um novo repositório aqui para a gente conseguir trabalhar. Então vamos lá, novo repositório aqui para mim, eu tenho a opção, vou colocar esse cara aqui no devfullcycle e eu vou chamar de githubsfc, legal? Vou deixar como público esse camarada aqui, não tem problema nenhum e eu vou criar esse meu repositório.

**[00:46]** Perfeito, tudo bonitinho aqui para mim, o que eu vou fazer agora vai ser logo em seguida vai ser o seguinte. Eu vou aqui em settings e aqui em settings eu vou buscar secrets e aqui eu vou colocar as minhas actions, os secrets que eu vou criar para as minhas actions aqui para mim, legal? Então o que nós vamos fazer aqui, deixa eu até aumentar aqui para ficar um pouco melhor para você ver, o que eu vou fazer aqui vai ser o seguinte, eu quero criar um novo secret para o meu repositório e esse meu primeiro secret vai se chamar docker username e que nesse caso é o Wesley Williams, beleza?

**[01:33]** E um outro secret que eu tenho que criar aqui também é o docker password e para eu pegar o docker password eu vou ter que ir no meu github docker hub aqui para mim, legal? Vou fazer o login aqui no meu docker hub e agora o que eu vou ter que fazer? Isso aí pode mudar conforme o tempo, às vezes muda e tudo mais, o que eu vou fazer? Eu vou aqui e eu vou em account settings, vamos lá, e ele tem uma parte aqui de security e ele tem tokens aqui para mim, tá vendo?

**[02:19]** Tem alguns tokens aqui inclusive que eu posso utilizar e eu vou clicar um new access token e eu vou chamar curso full cycle e vou dar um generate aqui para mim, legal? E agora o que eu vou fazer? Eu vou copiar esse cara aqui e eu vou colar esse cara aqui e vou adicionar esse meu secret e fique sossegado ou sossegada, tá? No momento que você está vendo esse vídeo, eu já mudei esse cara, tá bom? Mas é somente para a gente conseguir acompanhar esse camarada agora aqui.

**[03:05]** E agora que eu tenho esse cara, o que eu vou fazer? Eu vou querer testar, né? Então eu vou chegar aqui no meu repositório, vou dar um git init, vou dar um git add ponto, git commit menos m first commit, legal? Outra coisa que eu vou fazer, tem que mudar o branch para main, vou adicionar o remote, o repositório remoto, vou dar um git push origin main aqui para mim. Se eu fizer isso agora, os dados tem que ter vindo para cá, mas não só isso, o meu actions tem que começar a rodar e está rodando agora aqui.

**[03:54]** E a gente vai ver agora como é que esse camarada vai funcionar. Vou clicar aqui e vamos ver se vai funcionar esse cara aqui, ó. Ele está fazendo o build da minha imagem. E vamos ver se ele vai conseguir fazer o push com aquelas credenciais, né? Às vezes a gente come bola, vamos ver, ó. Mas aqui ele está fazendo o build da nossa imagem, ó. Vamos aguardar ele fazer o build aqui, está copiando, bonitão, preparando, conseguiu dar o push, e prontinho galera, rolou, aparentemente tudo ok.

**[04:43]** Vamos entrar agora aqui no docker hub, um general aqui, git ops, e agora sim, eu tenho o latest, mas eu tenho também, como que eu posso dizer, o hash que foi gerado ali para mim. Beleza? Então, estamos com a primeira parte funcionando, até agora nenhum probleminha, está rodando certinho. Nosso próximo passo, a gente vai ter que entender como que nós vamos fazer aqui. Beleza? Um grande abraço e até mais.

---

← [Criando fluxo de geração de imagem](../m02-na-pratica/f313-m02-a04-criando-fluxo-de-geracao-de-imagem.md) · [Criando manifesto Kubernetes](../m02-na-pratica/f313-m02-a06-criando-manifesto-kubernetes.md) →
