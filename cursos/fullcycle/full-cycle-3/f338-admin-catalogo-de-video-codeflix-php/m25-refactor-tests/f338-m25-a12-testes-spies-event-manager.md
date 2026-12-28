---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 12
titulo: "Testes spies event manager"
duracao: "04:38"
status: transcrita
conteudo_id: 8727
video_id: "38b08326-5096-4cbd-8a7c-8959ef423191"
temas: []
---

# Testes spies event manager

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Testes spies files storage](../m25-refactor-tests/f338-m25-a11-testes-spies-files-storage.md) · [Criando basevideounittest](../m25-refactor-tests/f338-m25-a13-criando-basevideounittest.md) →

## Transcrição

**[00:00]** O próximo agora que a gente vai fazer a verificação se é realmente chamando é o nosso EventManager e ele é bem interessante porque ele só vai ser chamado em um caso específico quando a gente fizer upload do vídeo, que é justamente a mídia do vídeo, a nossa entidade de vídeo. Mesmo que a gente faça upload de, por exemplo, trailer, do banner, da Thumb e Halfway, da Thumb, ele não vai chamar esse cara, então ele só vai ser chamado em um cenário muito específico. Vamos lá no nosso mock do EventManager, temos aqui o nosso path, beleza, vamos criar aqui o nosso inteiro chamado de times, beleza, eu passo lá o nosso times, recebendo a variável times. Poderia deixar no valor de full? Poderia, mas eu quero obrigar a passar ela aqui, então eu vou aqui, times, vai receber a variável, fica o mesmo padrão de nome, chamado timesCalMethodSpaceEventManager, vamos colocar o nome do método aqui, do nosso EventManager, beleza, então vamos definir essa variável, e eu vou deixar o valor de full de 0, perfeito, e vamos ver agora o que vai acontecer.

**[01:31]** Vamos ir nesse nosso input, roda esse teste aqui, passou, vira, neste daqui que não tem upload de arquivos, já é uma exceção, 0 também, então tem que passar também, roda aqui, passou, e neste daqui já muda as coisas, se eu rodo agora vai dar falha, deu algumas falhas, por quê? Porque quando eu passo, o nosso videofiber passa alguma coisa, ele está disparando adentro, se não já está ok, então logo eu preciso passar uma dinâmica, onde eu passo essa quantidade de vezes por chamada, se esse cara foi preenchido ou não, aí agora entra a questão de estratégia, eu posso verificar se esse valor está diferente de NULL, se tiver, aí eu posso dar um times e passar esse valor, passar um valor de 1, para falar que foi chamado, ou eu posso também passar ele através do nosso provider, mas de forma opcional, por exemplo, aqui é inteiro, por exemplo, ele ficou com o nome ruim, times call, vou chamar de times start, para ficar com o nome mais legível, este aqui eu vou chamar de times start, e o valor de pool, de 0, de forma que eu não obrigo passar esse cara, beleza?

**[02:59]** E agora aqui no nosso use case, eu passo aqui o nosso times call method path, passando o nosso times path, ou times event, que a gente vai chamar, times call melhor, vou chamar de event, e este aqui eu vou chamar de start, perfeito, aí quando vai disparar o evento? Agora a gente define o nosso provider, então nesse caso aqui, eu vou disparar o evento, sim porque eu mandei o arquivo, então aqui eu passo o nosso disperse, com o valor de 1, neste caso aqui, estou mandando também, com o valor de 1 também, de novo, neste caso aqui eu não mandei, não precisa nem passar, que ele vai pegar o valor de pool que é 0, perfeito, neste caso aqui eu não mandei também, vai pegar o valor de pool que é 0, então perfeito, vamos conferir aqui, perfeito, vamos dar esse teste aqui, passou, agora vou dar todos os testes do arquivo, passou, agora vou dar todos os testes de forma geral, e voilá!

---

← [Testes spies files storage](../m25-refactor-tests/f338-m25-a11-testes-spies-files-storage.md) · [Criando basevideounittest](../m25-refactor-tests/f338-m25-a13-criando-basevideounittest.md) →
