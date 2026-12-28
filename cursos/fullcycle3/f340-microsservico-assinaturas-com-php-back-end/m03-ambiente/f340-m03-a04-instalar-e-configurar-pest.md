---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Ambiente"
aula: 4
titulo: "Instalar e configurar pest"
duracao: "07:14"
status: transcrita
conteudo_id: 12761
video_id: "19a0d692-62fb-46b5-8bfe-195cda7c337b"
temas: []
---

# Instalar e configurar pest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Ambiente](f340-m03-ambiente.md)

← [Adicionar composer ao projeto e configurar psr 4](../m03-ambiente/f340-m03-a03-adicionar-composer-ao-projeto-e-configurar-psr-4.md) · [Instalar o mockery](../m03-ambiente/f340-m03-a05-instalar-o-mockery.md) →

## Transcrição

**[00:00]** O próximo passo que a gente precisa fazer é justamente instalar o nosso patch php que vai ser o nosso framework de testes e eu vou instalar ele aqui porque ele vai ser bem importante mesmo nessa etapa inicial e também a gente precisa instalar este outro daqui que vai ajudar bastante que é o mockery que vai ajudar a gente bastante a criar nossos mocks, fazer mocks das nossas classes, interfaces e etc. Vai ajudar bastante, bastante mesmo. Embora o próprio patch permita fazer isso, este cara aqui ajuda mais, inclusive o próprio patch recomenda utilizar ele. Enfim, vamos fazer a instalação deste cara aqui. Ele vai dar um erro porque o nosso setup não está 100% para funcionar, o que a gente precisa fazer? Eu vou mudar o nosso docker file, eu poderia ter feito isso antes, nele que eu vou instalar habilitar o xdebug, este é um ponto importante que ele precisa aqui, logo depois de fazer a instalação.

**[00:57]** Compose, utiliza o pico, install, xdebug, a gente habilita ele e muda as configurações do nosso win e do docker. Por hora que eu preciso fazer funcionar isso. Uma vez que eu mudei o meu setup, lembrando que este setup docker para uma aplicação php que não utiliza testes nem nada, funcionaria muito bem, mas para este caso específico eu preciso mudar. Vamos ver aqui, tem que reconstruir a nossa imagem, então docker compose, setup-d, menos menos, build, reconstruir, vai reconstruir o app, está refazendo ele, já está aqui o nosso pico instalado, o resto voltava no cache, vou guardar este procedimento aqui agora. Feito, ele fez e subiu aqui os meus containers, já deu certo aqui, vou acessar aqui de novo, nosso container app.conbash, agora eu volto aqui, copio o comando para fazer a instalação e vamos ver se vai dar certo.

**[01:56]** Ainda deu um erro aqui, falando que a gente não tem esta extensão instalada, o que eu vou fazer então para dar certo também, outra alternativa, veja que ele deu, está instalando bem aqui, mas não encontrou isto aqui. E o nosso próprio dockerfile, antes de instalar o próprio composer, eu posso fazer um run para atualizar, apt-get update, eu poderia até instalar também, até útil na verdade, o apt-get, instalar, menos y para confirmar a instalação, o git, git dentro do próprio container, não vai deixar a imagem mais pesada e está ótimo, deixa eu criar a imagem aqui de novo, vou dar um update, como a imagem é relativamente leve, então este procedimento é históricamente rápido, beleza, teste novo, colo o nosso comando outra vez e vamos ver se agora vai.

**[03:21]** Já vai, ele está achando que tem algumas extensões que ele precisaria, por exemplo zip, mas está conseguindo baixar pelo menos, está relativamente rápido porque está baixando o cache, porque além de baixar a dependência do patch, ele baixa várias outras dependências que ele também precisa, então veja aqui uma série de recursos que ele está trazendo para cá. Então vamos aguardar, eu vou pausar aqui, assim que finalizar a gente volta e continua. Continuando aqui, demorou bastante justamente por não ter esta extensão aqui, ele teve que fazer o download de cada package de forma diferente, ele me pergunta aqui se quer adicionar esse plugin, eu vou dar a opção de sim, ele me pergunta se eu quero alar o plugin também, eu vou confirmar que sim, agora já está no processo final.

**[04:10]** Pronto, depois de um bom tempo finalizou aqui, realmente demorou bastante por conta de não ter todas as extensões certinhas, mas foi, beleza, então já tem o patch aqui como dependência, o dev dependência, aqui ó, firedev, alar os plugins também está aqui, alar os plugins, ok, beleza, só usar um commit disso aqui. A gente abriu o xdebug e aqui a gente instalou o nosso patch.

**[05:02]** Pronto, vamos para o próximo passo, voltando a atualização, a gente vai usar esse comando, vai pegar aqui o binário do patch e já dá um init, ele já faz todos os procedimentos precisos ali, já criou todas as configurações, ele entrega de graça, veja aqui ó, ele pergunta se eu quero dar um start no GitHub, eu posso colocar sim ou não, tanto faz, ele já criou aqui o nosso phpunit, por enquanto esse phpunit está ok, aí ele entende que o nosso path, ou seja, o nosso projeto está dentro de app, na realidade está dentro de source, core, tem aqui que vai estar, os nossos testes estão todos com o sufixo teste, dentro de testes, beleza, já criou o nosso direto a testes, tem aqui os testes de integração, testes de unidade, unit testes, trouxe aqui as configurações do patch, as configurações iniciais, por enquanto eu não preciso mudar nada, e trouxe esse testcase que depois a gente vai ter umas mudanças nesse conteúdo aqui ao longo do tempo, e por último para testar, é simplesmente rodar aqui esse comando, pegar o binário do teste, do patch, e simplesmente rodar, rodar todos os nossos testes, então veja que rodou aqui os nossos exemplos, ele tem esse exemplo aqui ó, bem simples, e tem isso aqui de integração, bem simples também, e ok, então já funcionou, agora só para finalizar aqui, o que eu vou fazer, toda vez que eu estiver editando todo esse comando aqui, ponto, barra, vendor, bin, teste, teste, eu vou vir aqui no nosso composer, vou criar aqui em qualquer lugar um script, aqui no script

**[06:48]** eu defino um alias, qual vai ser o nosso script, vou chamar de teste por exemplo, toda vez que eu dar o teste, ele vai rodar esse comando aqui para mim, então agora eu posso vir aqui eu simplesmente, vou dar um composer, teste, ele já roda esse comando para mim, e deu na mesma, ficou muito mais enxuto, mais simples de trabalhar, é isso aí, e bora continuar.

---

← [Adicionar composer ao projeto e configurar psr 4](../m03-ambiente/f340-m03-a03-adicionar-composer-ao-projeto-e-configurar-psr-4.md) · [Instalar o mockery](../m03-ambiente/f340-m03-a05-instalar-o-mockery.md) →
