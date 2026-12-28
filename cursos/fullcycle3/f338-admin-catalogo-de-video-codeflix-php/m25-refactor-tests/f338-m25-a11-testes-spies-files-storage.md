---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 11
titulo: "Testes spies files storage"
duracao: "04:11"
status: transcrita
conteudo_id: 8726
video_id: "e7a453c3-0177-4dc3-960e-ca37cd3a9291"
temas: []
---

# Testes spies files storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Testes spies database transaction](../m25-refactor-tests/f338-m25-a10-testes-spies-database-transaction.md) · [Testes spies event manager](../m25-refactor-tests/f338-m25-a12-testes-spies-event-manager.md) →

## Transcrição

**[00:00]** O próximo então que a gente vai fazer o nosso SPACE é justamente o nosso FIRE STORAGE. Vamos abrir com o nosso MOC de FIRE STORAGE tem apenas um MADSTORE, beleza? Então vamos fazer aqui, INT, CALC, TIMES, vamos chamar de TIMES. Beleza? Aí como tem apenas um parâmetro, não precisa nem deixar a linha de baixo dessa forma, deixar assim. E aqui eu passo um SPACE, ou seja, um TIMES, e aqui eu passo a várias outras. É um nome bem específico, TIMESCAL. Beleza? Agora vamos lá no nosso, onde eu criei esse MOC.

**[00:48]** E aqui o nosso STORAGE, a gente passa então essa variável que eu vou criar agora. A nossa INT, TIMES, CALC, MADSTORE, o nosso FILE STORAGE. Beleza? Então o valor de BOOT é zero, porque na maioria dos casos é zero. Aqui eu vou dar um passo no nosso TIMES. Perfeito?

**[01:35]** Vamos ver isso daqui, o que acontece? CONTROL T R, passou. Este daqui, DECEPT, CONTROL T R, passou. Já neste daqui que tem arquivos, o nosso apelo de arquivos, aqui já vai dar EO. E já deu EO. Olha só, está esperando o zero, mas chamou três vezes. Então a gente tem que usar a dinâmica, como a gente trabalha com eu vou passar três vezes, porque realmente chamou três vezes para fazer o apelo dos arquivos. Então, chamou duas, porque está variando, em alguns casos vai ser cinco, a quantidade de arquivos que a gente está passando lá, ou seja, chamou cinco.

**[02:24]** Depende de cada teste, inclusive este aqui vai ficar bem legal agora. Então aqui eu vou passar uma outra variável, aí eu posso... só para indicar qual variável é, vou chamar TIMES, por exemplo, CALL, ou STORAGE CALLS, TIMESTORE. Então neste caso aqui eu estou usando o apelo de cinco arquivos, então veja que em todos aqui eu passei dados. Então a quantidade de vezes que ele vai ser chamado Beleza? Vamos para o próximo. Neste caso aqui, um, dois, três. Então passamos três. Neste caso aqui, nós temos, aqui não, aqui não, apenas duas. E neste caso aqui, zero.

**[03:18]** Depois eu posso, por exemplo, deixar um valor de VU, caso eu quisesse, zero. Perfeito. Agora a gente está passando mais um parâmetro aqui para o nosso PROVIDER. Aqui, o último parâmetro que a gente definiu lá é um inteiro chamado, por exemplo, TIMES CALL, a quantidade de vezes que foi chamado. A gente tem este valor aqui, e aqui no nosso GREAT USER CASE, a gente vai mandar o nosso TIMES CALL, e cadê o nosso METRO STORAGE FILE? Isto aqui. A quantidade de vezes que foi chamada, e ficou dinâmico. Coloco os testes aqui, passou, maravilha. Agora eu vou dar todos os testes deste arquivo, ou todos os testes em geral, o que a gente faz? E passou, perfeito.

---

← [Testes spies database transaction](../m25-refactor-tests/f338-m25-a10-testes-spies-database-transaction.md) · [Testes spies event manager](../m25-refactor-tests/f338-m25-a12-testes-spies-event-manager.md) →
