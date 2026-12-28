---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 76
titulo: "Testando o NotFound no UpdateVideo"
duracao: "06:24"
status: transcrita
conteudo_id: 10133
video_id: "fa25f09b-bb56-4449-b4c5-f6a478ff0aa1"
temas: []
---

# Testando o NotFound no UpdateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Atualizando testes da entidade Video com o update do Rating](../m16-videos-use-cases/f336-m16-a75-atualizando-testes-da-entidade-video-com-o-update.md) · [Testando a validação de inputs inválidos](../m16-videos-use-cases/f336-m16-a77-testando-a-validacao-de-inputs-invalidos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar prosseguimento e voltar lá para o nosso use case, né? Só que agora eu vou fazer um teste que, bom, ele vai ser um teste bem simples, mas é um teste importante a gente fazer, que é verificar, né? Se, poxa, quando eu vou dar o update, se eu passar uma ID que não existe, eu tenho que me dar um erro, né? Me retornar um erro ali, avisando que não existe, me quebrar, enfim, retornar algum problema ali pra mim. Então, é isso que a gente vai fazer nessa aula, ok? A gente vai fazer o teste e se eu passar uma ID que não existe, o que vai acontecer, ok? Então, bora lá! Bom, eu já tô aqui, né? Eu vou só ir pro nosso teste do application aqui, voltar pra ele. Tirar esses breakpoints aqui.

**[00:46]** E vamos criar aqui o nosso... Vou copiar o que já tá aqui mesmo. A gente vai ter que tirar bastante coisinha, mas a gente pode pegar como base. Então, update video. Show. Shows when video not found. Vai ser o mesmo aqui o nome, né? Shows when video not found, ok? E aí, nesse caso aqui, eu não vou ter mais que você pôr o vídeo, né? O meu input, eu vou gerar um guia de qualquer. Guia de... meu guia de... ok. E aí, beleza, né? Vai vir com um dado, vai vir com um ID randômico ali.

**[01:32]** E aí, no meu vídeo repository, né? Eu vou fazer com aquele... Bora com aquele chamado get. E aí, pode ser qualquer guia de... Já não preciso mais focar nessa igualdade aqui. Bom, eu vou mandar um exception aqui. Shows. Shows async. Eu vou fazer um new not found. Not found. Exception. Vamos ver se ele encontra o nosso not found exception. É essa. É lá da application. Opa, achou sim. E aí, aqui a gente passa mensagem, né? Pode passar uma mensagem qualquer. Eu vou passar a...

**[02:17]** Vídeo not found. Vamos passar o ID. E aí, o ID vai ser... é, na verdade nem precisa do ID, não. Vídeo not found. Porque, bom, é só pra gente ver se a exception chegou aqui. Vídeo not found. Perfeito. Então, eu vou executar, mas aí eu vou fazer uma action aqui. Var action. E aí, essa action, eu preciso que ela me... Chegue aqui o exception que deu ali, né? Na hora que executou, eu preciso que ele chegue aqui. E aí, vamos então fazer aqui o nosso... Action. Choose. Show.

**[03:05]** Shows async. Shows async, né? Eu preciso que ele jogue X. De maneira assíncrona. Not found exception. Começarem, né? Ponto with message. E aí, a mensagem é a mensagem que a gente colocou, né? Vídeo not found. Ok. Vídeo not found. Perfeito. Vídeo repositório. Verify all. Beleza, eu quero que ele tenha chamado. Verifico se ele chamou realmente aqui. Mas se ele jogou exception, é porque ele chamou. Opa, esse cara é assíncrono, né? Então, vamos no novel 8. Bom, se ele... Verify all aqui, aí ele... Vai de fato, né? Executar. Se ele chegar aqui.

**[03:50]** O que eu preciso testar, na verdade mesmo, é se ele não chamou update. Porque isso eu não quero que aconteça de maneira alguma. Então, verify update aqui. Pode ser um update com... Com isN aqui. Eu não preciso me importar mais com esse cara. IsN. E aqui eu só verifico se ele não chamou esse cara. E também se ele não chamou esse outro cara. Never e Never. Só pra garantir que ele não, né? Se deu exception, deu algum erro, ele não continuou executando e chamou ninguém. Na verdade eu vou ter que quebrar aqui sim. Vou botar o verbo em cima, né? Vai ficar melhor.

**[04:37]** Esse outro cara também. E aí o output, nem vai ter output, porque já vai dar o exception. Então, é isso que eu preciso testar. Vamos ver o teste que já está acontecendo. Cadê o nosso... Vou colocar aqui... O nosso vídeo. Cadê o update vídeo, update vídeo. Não sei por que ele não mostra em ordem alfabética. Não sei por que ele não mostra em ordem alfabética, né? Vamos colocar assim. Pelas traits mesmo. Pelas traits e pela class. Class traits, ok. Então, vai ser ali no application. Application, ok. Cadê o nosso vídeo? Application, getGenerals. Vai ser o update vídeo, né?

**[05:22]** Update vídeo, esse cara aqui. Engraçado, ele também inverteu, né? Por que ele não colocou o application aqui depois? Mas enfim, tá tudo certo. Update vídeo, tem os dois testes aqui, vamos rodar. E passando. Os dois testes que estão passando, né? Tanto o update do BaseScreen que a gente testou na última aula, quanto também o update ali do NotFound, né? Quando o update não tem, eu quero que ele receba uma exception aqui por fora de que não foi encontrado, né? Aquele cara. Isso aí tá acontecendo, vamos aí. Na próxima aula a gente parte, então, pra fazer a parte de testes com a questão das imagens, né? E aí vai envolver também até um pouco do upload.

**[06:10]** Então, tem a parte das imagens pra gente fazer, depois tem a parte das mídias. Vai ser bem legal. E aí tem bastante coisinha pra gente ainda fazer referente ao update, beleza? As próximas aulas a gente manda bala, então, nessas outras partes. Obrigadão por estar comigo na próxima aula e até a próxima. Valeu, abraço.

---

← [Atualizando testes da entidade Video com o update do Rating](../m16-videos-use-cases/f336-m16-a75-atualizando-testes-da-entidade-video-com-o-update.md) · [Testando a validação de inputs inválidos](../m16-videos-use-cases/f336-m16-a77-testando-a-validacao-de-inputs-invalidos.md) →
