---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração usecases de gêneros"
aula: 6
titulo: "Testes de integração usecase de atualizar gênero"
duracao: "07:40"
status: transcrita
conteudo_id: 8038
video_id: "eff079a3-b91e-418b-b286-667c7fbdf186"
temas: []
---

# Testes de integração usecase de atualizar gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração usecases de gêneros](f338-m13-testes-de-integracao-usecases-de-generos.md)

← [Testes de integração usecase de listagem de vários gêneros](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a05-testes-de-integracao-usecase-de-listagem-de.md) · [Testes de integração usecase de deletar gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a07-testes-de-integracao-usecase-de-deletar-genero.md) →

## Transcrição

**[00:00]** Assim, para ser bastante honesto, os nossos testes de integração aqui do nosso use case de general, o que a gente realmente precisa, ou precisava, para validar pontos estratégicos, é o de create, porque ele tem ali história exceptions, porque ele tem rollback, e também o nosso de update. Tirando isso, os outros são opcionais, de certa forma eles já estão testados para o campo reposita. A gente já tem também os testes de unidade, revalida cada itensinho dele ali, mas o que realmente interessa para a gente é esses dois. Eu vou trabalhar agora no segundo mais importante, que é o de update. Então, para facilitar para a gente aqui, eu vou em nossos testes, vou pegar o nosso próprio create aqui, vou dar um ctrl-shift-s nele, vou salvar ele com o nome de update-general, vou renomear aqui o nome da class, update-general, aqui, a gente vai utilizar o nosso general, os did-use daqui a pouco a gente muda, aqui está ok, vamos linha por linha.

**[01:08]** Então, vamos chamar aqui de teste update, inclusive lá no nosso repositório, deixa eu fazer um teste aqui, eu não lembro se, se é bom que a gente pegue mais uma falha. Aqui no nosso update, a gente está fazendo síntese, porque precisa fazer síntese novamente. Olha só, pegando aqui o teste, vou pegar aqui o correto. Putz, está bem zoadão. Deixa eu pegar aqui o nosso repositório, entropei, venho aqui no nosso update, aqui no nosso update, no update a gente não fez a síntese aqui.

**[01:56]** Precisa fazer síntese, porque no update, o nosso front-end vai enviar para cá esses dados. Então, de qualquer forma, a gente deu síntese, essa é a vantagem do Laravel também, porque fazendo síntese fica bem fácil, a gente atualiza o general, atualiza as categorias dele, fazendo síntese, e só isso. Nem vou rodar os testes, vou rodar todos os testes, se eu quiser rodar todos os testes, ctrl alt L aqui para rodar todos os nossos testes, está passando normal, não quebrou nada. Beleza? Então eu já peguei um bug, algo que eu tinha esquecido, e passou batido inclusive nos nossos testes do próprio repositório. Então vamos testar o nosso update, beleza, aqui cria o testinho, a gente está criando no caso, 10 categorias, agora a gente vai utilizar o nosso use case de update, update-gen-use-case.

**[03:06]** Ok? Esse aqui eu posso ter que remover. Está andando ali para baixo, daqui a pouco a gente resolve isso. Então eu criei 10 categorias, peguei esses IDs, estou criando então, não estou criando. Aqui, a gente está editando, nesse execute aqui, o que a gente espera? Ele passa um gen-update-input.jo, vamos cortar esse cara, e nele, o que a gente passa? O ID, o name e as categorias de forma opcional.

**[03:52]** Beleza, então vamos passar aqui os dados. Qual o ID do genre que eu vou editar? Não tenho que persistir algo no banco. Então, genre, a gente pega o nosso model, vector, rate, a partir de agora eu tenho um genre no banco, então eu vou passar um valor um ID, o name, que já é o name que eu vou atualizar, chamado, por exemplo, new name, e o ID das categorias. Lembrando que, esse ID das categorias, no momento de editar também o nosso fonte, a gente envia elas. Se não enviasse, eu precisaria fazer uma test e detect, aí seria mais difícil.

**[04:48]** Como vai enviar, fica mais fácil. Vamos categorizar isso, a gente passa os IDs das categorias. Este daqui. E agora eu verifico se na tabela de genres existe algo com este nome aqui, ou seja, para validar se realmente atualizou, e a gente verifica também se existe dez categorias na tabela de categoria de genre, aí você pode mudar o valor aqui para 15, enfim. Então este teste aqui, teoricamente está ok. Vamos rodar só ele. Está passando, vamos para o próximo. Este aqui do not found. Eu preciso testar ele? Sim, eu vou testar ele também.

**[05:38]** Vou testar este também. O que eu vou fazer então? Copio tudo aqui. Até aqui. Deixei o not found certinho. Mudou tudo aqui. Beleza? A única coisa que eu vou incrementar aqui neste categoria de ID, um ID fake. Vamos lá, rebush. Rebush. Pega a nossa rede de categorias, para colocar um fake ID. Ele tem que explorar um exception. Que é justamente o nosso not found exception. Test, exception, update.

**[06:26]** Genre, category, ID, invalid. Perfeito. Passou também. E vamos para o nosso último. O que a gente faz no nosso transaction. Este transaction eu vou copiar daqui. Test transaction. Test transaction, update. Enrola tudo aqui. A diferença agora é que o jogo está escrevendo um try catch. Um try. E deu certo. Eu tento fazer isso, aí tem os meus dados aqui no banco. Se falhou, ou seja, teve alguma exceção por qualquer motivo, aqui na tabela tem que ter 0 registros.

**[07:16]** E na tabela de generals, também tem que ter 0. Ok, pausou este teste aqui. Passou. Para desengarro de consciência, ctrl alt aqui, meu atalho. Pausou todos os testes deste arquivo. Então, o nosso update foi bem fácil, porque a gente já tinha um query pronto. E passou também certinho. É isso aí, e bora para a nossa próxima aula.

---

← [Testes de integração usecase de listagem de vários gêneros](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a05-testes-de-integracao-usecase-de-listagem-de.md) · [Testes de integração usecase de deletar gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a07-testes-de-integracao-usecase-de-deletar-genero.md) →
