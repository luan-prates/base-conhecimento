---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testar exceções de eventos"
aula: 7
titulo: "Mover testes para o base test"
duracao: "02:17"
status: transcrita
conteudo_id: 9148
video_id: "9c266ddd-fc58-47b6-9a9b-34f9056ed0d9"
temas: []
---

# Mover testes para o base test

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testar exceções de eventos](f338-m32-testar-excecoes-de-eventos.md)

← [Testar exception de eventos](../m32-testar-excecoes-de-eventos/f338-m32-a06-testar-exception-de-eventos.md) · [Refatorar namespaces tests do vídeo](../m32-testar-excecoes-de-eventos/f338-m32-a08-refatorar-namespaces-tests-do-video.md) →

## Transcrição

**[00:00]** O que acontece? A gente fez todos os nossos testes de exception dos eventos lá no nosso use case de criação, que é o nosso createVideoUseCaseTest, porém, esses mesmos eventos aqui, eles podem acontecer também no nosso processUpdate, porque acontecem os mesmos eventos, as mesmas operações. Porém, felizmente, a gente ainda tem aqui o nosso baseVideoUseCase. Então, tudo que eu quero centralizar para testar nos dois casos, eu posso jogar para cá. Então, o que eu vou fazer? Vou dar um ctrl-x nesse cara aqui, em todos esses testes de exception que a gente fez, vou dar um ctrl-x nisso daqui, e vou simplesmente mover aqui para o nosso base. Movo para o base. Beleza? Agora a gente tem que importar as classes. A vantagem daqui é que como é um arquivo de teste, então, o nosso IntelliSense ajuda a completar. Então, eu vou importar o evento. Cuidado para importar do name e space corretos, que é uma facete.

**[00:59]** Vai estar aqui acertando o PHP. Ctrl-Able. Tá tudo certo. Vou dar o teste aqui de novo e vamos ver. Ctrl-Alt-F para rodar todos os testes do arquivo. Falhou um. Vamos ver por que. Encontrou um registro em qual o teste falhou. É o TransactionException. Este daqui falhou. Este daqui. TransactionException. E por que dessa falha? Deixa eu ver se importei Não importou e também não está acusando o erro. Importei agora. Vamos rodar de novo os testes. Ctrl-Alt-F e passou com sucesso. Um errinho simples aí que eu poderia ter pegado de novo. Então, com isso a gente corrigiu os erros, centralizou agora e veja que esse mesmo processo de Transaction, de eventos, a gente testou agora tanto no nosso Create quanto no nosso Update. Feito isso, resolvemos este caso. É isso aí e bora para a nossa próxima aula.

---

← [Testar exception de eventos](../m32-testar-excecoes-de-eventos/f338-m32-a06-testar-exception-de-eventos.md) · [Refatorar namespaces tests do vídeo](../m32-testar-excecoes-de-eventos/f338-m32-a08-refatorar-namespaces-tests-do-video.md) →
