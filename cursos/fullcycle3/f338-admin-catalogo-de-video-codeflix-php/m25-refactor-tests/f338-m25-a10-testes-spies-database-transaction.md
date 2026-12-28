---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 10
titulo: "Testes spies database transaction"
duracao: "03:24"
status: transcrita
conteudo_id: 8725
video_id: "7f879188-7062-44ce-86b8-b726d23a6603"
temas: []
---

# Testes spies database transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Testes spies repositório](../m25-refactor-tests/f338-m25-a09-testes-spies-repositorio.md) · [Testes spies files storage](../m25-refactor-tests/f338-m25-a11-testes-spies-files-storage.md) →

## Transcrição

**[00:00]** Continuando o nosso processo de verificação se os métodos foram chamados ou não O próximo que a gente vai testar aqui é o nosso transaction Vamos lá no nosso método createModTransaction Nós temos aqui o método commit e o rollback Vamos saber como para estes valores Então aqui, int timeStall commit Nós deixamos o valor de full, obriga a passar estes valores, aí fica até o critério Int timeStall rollback Beleza Então agora eu passo estes valores de forma dinâmica Aqui eu passo um times E o mesmo eu faço para cá Beleza Então agora eu coloco os pins nos nossos transactions Agora lá no nosso create, tem aqui uma bem grande espécie que a gente vai diluir Importante isso Então temos aqui o nosso createUserCase E aqui no transaction eu vou ter estes dois valores Então eu vou criar aqui um novo variável para isto Int times call Aí o método commitTransaction Que é o mockTransaction Vou deixar o valor de full de 1 Então por default, se acontecer tudo certo, chamo uma vez E o mesmo aqui agora para o nosso rollback Rollback

**[01:40]** O valor de full vai ser zero, só vai acontecer se tiver uma exceção E a gente teria que fazer um teste para gerar essa exceção Esse teste que depois de fazer com eventos, é um teste de integração Você verifica os valores do evento, se for um evento, você faz um eventLightner Faz um exception, para fazer um exception propósito no seu teste E verifica se realmente fez o rollback Beleza Deixa só para a gente ver se não deu um trycatch ali Vamos agora no nosso transaction A gente vai chamar o nosso times commit Passando a variável commit Beleza E agora a gente passa o nosso times call rollback Passando a variável rollback Certo Perfeito Esse daqui tem que passar, deixa eu rodar ele Passou Esse daqui já muda as coisas, porque no nosso exception Não vai chamar o commit ou o rollback Então você já muda as coisas, eu passo para o times call commit E o valor de full a 1, eu passo para 0 Roda ele também Passou E este daqui, o upload O upload tudo certo, ele vai chamar o commit 1 vez e o rollback 0 vez Com o rollback todo certo do arquivo, continua funcionando da mesma forma A gente fez o speed também no nosso mock de transactions, bem importante

---

← [Testes spies repositório](../m25-refactor-tests/f338-m25-a09-testes-spies-repositorio.md) · [Testes spies files storage](../m25-refactor-tests/f338-m25-a11-testes-spies-files-storage.md) →
