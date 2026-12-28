---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Conceitos básicos"
aula: 2
titulo: "Relembrando fluxo tradicional"
duracao: "07:45"
status: transcrita
conteudo_id: 9188
video_id: "e4539b0c-ccbc-475b-8c45-ebc231eb7afe"
temas: []
---

# Relembrando fluxo tradicional

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Conceitos básicos](f313-m01-conceitos-basicos.md)

← [Introdução](../m01-conceitos-basicos/f313-m01-a01-introducao.md) · [Como GitOps funciona](../m01-conceitos-basicos/f313-m01-a03-como-gitops-funciona.md) →

## Transcrição

**[00:00]** Bom, pessoal, então vamos lá. Cada dia a gente escuta uma moda, um nome diferente para a gente fazer diversas coisas. E normalmente essas diversas coisas são coisas que a gente vem fazendo muito durante todos esses anos. E um desses nomes novos, essa técnica nova aí que a gente tem, é a técnica chamada de GitOps. Vamos tentar entender como é que funciona toda essa história. Mas primeiro eu quero te falar basicamente, vamos relembrar como que é o fluxo de entrega de uma aplicação, e depois a gente vai fazer um comparativo com o fluxo de uma aplicação que está trabalhando com o GitOps, legal?

**[00:51]** Então a primeira coisa que a gente tem que imaginar aqui é que a gente tem aqui a nossa aplicação, ou seja, o código-fonte, legal? Então aqui eu estou na máquina do meu desenvolvedor, que eu tenho aqui o meu código-fonte. Depois disso, o que a gente tem? A gente tem um repositório Git, que é onde a gente vai colocar o código dessa nossa aplicação. Quando nós colocarmos o código nesse repositório Git, o que vai acontecer? A gente vai iniciar um fluxo automático, então eu mando aqui para cá, quando esse código entra, a gente inicia um fluxo aqui.

**[01:47]** E eu vou colocar esse fluxo aqui como um fluxo de CI, de Continuous Integration, legal? Esse fluxo aqui, o que ele faz? Ele roda os testes, ele verifica coisas de segurança, gera artefatos, eventualmente gera uma imagem da sua aplicação, legal? E depois disso, quando a gente tem esse fluxo aqui de CI, a gente entra num outro fluxo de CD, que é quando a gente aprova esse CI, esse cara aqui vai para o branch master e a gente joga isso no nosso cluster. Então vou pegar aqui, vou colocar o nosso cluster aqui, o nosso K8S, o Kubernetes Cluster, a gente aplica essa parada aqui.

**[02:44]** Isso aqui, de forma geral, é muito comum, é o que a gente vem aprendendo durante todos esses tempos. Agora, o que acontece aqui? Para a gente fazer isso aqui funcionar, o que eu preciso? Aqui nesse meu processo, eu preciso gerar uma imagem. Vou colocar uma imagem docker, legal? Não tem como eu fazer isso, eu vou fazer, eu vou gerar aqui essa minha imagem docker aqui nesse meu processo, legal? E quando eu fizer esse meu processo de CD, o que eu vou fazer? Eu vou aplicar o nosso manifesto do Kubernetes com a nova imagem, tá?

**[03:31]** Então vou colocar aqui, nova imagem, legal? É isso que a gente acaba fazendo, então esse é o nosso fluxo comum de trabalho, tá? A gente tem uma imagem e tudo mais, e o Kubernetes a gente faz o deploy aqui, legal? Porém, quando a gente está fazendo isso, a gente tem, vamos dizer assim, algumas desvantagens. Eu vou dar um exemplo aqui para mim, como que eu sei, de cara sempre, a versão daquilo que eu estou rodando? Eu tenho que colocar lá no meu Kubernetes uma version, legal? Como que eu sei e como que eu garanto que o que está rodando no meu Kubernetes é o que está no meu Git?

**[04:18]** Na realidade eu não garanto, eu parto do princípio, que sei lá, o que foi parar no meu branch main, branch master, é o que está rolando no meu Kubernetes. Mas se a gente teve algum problema, ou se a gente teve qualquer coisa nesse fluxo que não bateu dessa forma, o que vai acontecer no final das contas? Eu nunca vou ter a certeza de que o que está rolando realmente no master é o que realmente está em produção. E isso aí, com a gente, acaba gerando alguns problemas. A gente não sabe se aquilo foi aplicado, se não foi, a gente fica dependendo pra caramba da nossa ferramenta de CI, a gente fica dependendo de uma série de coisas, legal?

**[05:04]** E como que a gente consegue deixar tudo isso aqui mais suave? E é aí que entra essa parada do GitOps. Se você perceber aqui, tudo que a gente fez aqui foi a partir do quê? De um push que a gente jogou aqui no Git, ou de uma pull request que você acabou abrindo. Mas o Git é só um repositório. Nesse nosso caso, ele não está sendo, vamos dizer, protagonista. Ou seja, esse cara aqui é só um lugar pra gente guardar as coisas. O que tem no meu cluster rodando, de uma forma geral, não tem correlação com o que está no meu Git.

**[05:53]** Faz sentido pra você? Se alguém chegar e aplicar uma nova imagem, um novo manifesto aqui no Kubernetes, de uma outra imagem Docker, dessa parte pra cá, há um isolamento muito claro. O que está rodando no meu cluster não tem nada a ver com o que está rodando aqui, se alguém chegar e meter a mão nesse meu cluster. Agora, como que a gente conseguiria deixar todo esse ambiente realmente, como que eu digo, integrado, e não somente integrado? Como que eu consigo garantir que o que está rodando no meu cluster é realmente o que está rodando, é a versão daquilo que eu fiz no meu Git, no meu repositório Git.

**[06:42]** Então o GitOps parte exatamente do princípio. Ele usa, no final das contas, as técnicas que a gente tem de infraestrutura como código, sistemas com infraestrutura declarativa, pra que? Pra que a gente consiga fazer com que todo esse fluxo faça parte de uma coisa só e não gerar esse isolamento tão forte como a gente tem hoje. Se eu colocar aqui um olá mundo no meu cluster, isso não significa que aqui no meu repositório eu tenha um olá mundo. E com o GitOps é exatamente isso que a gente vai fazer. Somente pra esse vídeo não ficar muito grande, eu vou parar por aqui e no próximo vídeo eu quero mostrar pra você a ideia de como que a gente acaba trabalhando com o GitOps e você vai entender um pouco a diferença, eu acredito que vai ficar mais claro pra você entender toda essa diferença.

**[07:43]** Fechou? Então, vamos nessa.

---

← [Introdução](../m01-conceitos-basicos/f313-m01-a01-introducao.md) · [Como GitOps funciona](../m01-conceitos-basicos/f313-m01-a03-como-gitops-funciona.md) →
