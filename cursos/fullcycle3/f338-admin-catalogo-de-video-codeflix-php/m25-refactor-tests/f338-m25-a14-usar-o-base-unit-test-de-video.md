---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 14
titulo: "Usar o base unit test de video"
duracao: "04:06"
status: transcrita
conteudo_id: 8729
video_id: "26c11a5b-c1fc-455e-bb73-2beb71f8ac01"
temas: []
---

# Usar o base unit test de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Criando basevideounittest](../m25-refactor-tests/f338-m25-a13-criando-basevideounittest.md) · [Criar o teste unitário de update de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a01-criar-o-teste-unitario-de-update-de-video.md) →

## Transcrição

**[00:00]** Beleza, então a gente criou o nosso BaseVideoUserCase, e agora o que a gente vai fazer? Vim no nosso Create e utilizar esse cara. Então esse Create agora, tanto o Create quanto o Update, ele não vai mais estender de teste case, mas sim do nosso BaseVideoUserCase. Uma vez estendeu ele, ele já está chegando aqui comigo, porque eu preciso agora implementar esses métodos. Então eu vou vir aqui e implementar esses métodos. Antes de implementar isso, o que eu vou fazer? Eu vou enxugar tudo isso daqui, vou deixar apenas aqui o nosso teste de Input e Output, colo isso daqui, daqui a pouco eu vou corrigir esses métodos, e o resto que eu posso deletar tudo, porque tudo já está lá no nosso Base.

**[00:46]** Beleza? Veja que ficou bem chuta esse cara aqui agora. Aqui como é que ficou? Eu tirei o Substract, a reservada, e vamos definir então a assinatura dos nossos métodos. Qual que é o nome da Action desse cara daqui? Então eu faço um Return, a Action desse é Insert. Já ficou um dinâmico bem legal. Qual que é o UseCase deste caso aqui?

**[01:31]** É no caso esse nosso UseCase, posso até deixar aqui Create mesmo, não precisa renomear para UseCase não, deixa bem nítido mesmo. Então eu faço um Return, e a Class do nosso UseCase. E no nosso MockInput, eu acabei deletando um MockInput daqui, eu vou pegar aqui o que tinha no MockInput anterior, ele aqui, MockInput, MockInput, aqui. Eu pego a assinatura dele. Não precisa falar que vai retornar String? Nem precisa falar o tipo.

**[02:16]** Esse aqui está falando que vai retornar String e está errado. Então veja que o nosso Create, deixa eu dar um CTRL B com o Astral Iron, ele está bem enxuto. Vamos ver todas as Classes que eu não estou utilizando mais. Tem muita coisa que eu não estou utilizando mais. Tudo a gente centralizou certinho. Então ele tem apenas o método nameActionRepository, com o método insert, temos o nosso GetUseCase, retornando com a Class do nosso UseCase, o Mock de entrada e de teste mesmo, nós temos apenas o nosso teste aqui, que eu posso deixar assim se eu quiser.

**[03:09]** Então ele só tem apenas o teste, que vai ter o teste entrada e saída, para definir qual é a entrada do nosso Reset e qual é a saída. Então apenas isso. Vou instalar o meu portão aqui, este T2. E esse Output aqui. Beleza. Portão aqui certinho, tudo bonitinho. E está legal. Agora vamos para a hora da verdade, rodar os testes e ver se já pega algum bug. CTRL-ALT-F. E passou certinho, de primeira, olha só.

**[03:55]** Vamos de novo, CTRL-ALT-L, rodar todos os testes, ver se pega algum bug. E, para minha surpresa, passou de primeira. Então é isso aí, e bora para a nossa próxima aula.

---

← [Criando basevideounittest](../m25-refactor-tests/f338-m25-a13-criando-basevideounittest.md) · [Criar o teste unitário de update de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a01-criar-o-teste-unitario-de-update-de-video.md) →
