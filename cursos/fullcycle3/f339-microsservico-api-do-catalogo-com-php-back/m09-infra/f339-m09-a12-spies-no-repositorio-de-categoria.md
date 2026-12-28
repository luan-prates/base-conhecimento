---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 12
titulo: "Spies no repositório de categoria"
duracao: "05:14"
status: transcrita
conteudo_id: 11153
video_id: "a6c22477-9a8d-48a3-a27d-b3253d6afc6f"
temas: []
---

# Spies no repositório de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Unit test no repositório de categories findall](../m09-infra/f339-m09-a11-unit-test-no-repositorio-de-categories-findall.md) · [Testar repositório de categoria findone](../m09-infra/f339-m09-a13-testar-repositorio-de-categoria-findone.md) →

## Transcrição

**[00:00]** Eu vou deixar pra gente verificar a questão de retorno no teste de integração, acho que vai fazer mais sentido, por isso que eu vou testar o comportamento de forma mais individual. Por exemplo, eu quero verificar aqui agora o nosso MathFindWall, realmente passamos o nosso MathSearch e passamos os dados corretos, então por exemplo, se eu passo aqui pra filtrar pelo nome chamado testName, ele está passando esse cara pra lá, então a gente tem que validar isso, é exatamente o que a gente vai fazer agora. A gente tem aqui o nosso nReturn, o nosso MathSearch, agora eu vou verificar se realmente está passando os dados, então aqui a gente faz um if, e aqui eu verifico o que ele está passando pra lá, mas o que ele passa pra lá, o nosso MathSearch, ele passa esses parâmetros, e esses parâmetros a gente tem um array, nesse array ele tem um índice, esse índice daqui eu posso verificar inclusive se está passando esse índice, mas se eu tivesse pegado esse valor aqui do nosso env, ficaria até mais dinâmico, mas enfim, agora eu consigo nesse teste unitário garantir que ele está passando exatamente esse valor, então a gente amarra isso também.

**[01:06]** Então vamos validar se ele está passando os nossos parâmetros corretamente, assim como eu espero. Vamos lá, deixa eu copiar aqui, então o que eu espero que ele passe quando eu mandar um valor, depois a gente trabalha com datasets, especialmente no nosso teste de integração pra testar vários cenários possíveis, então eu espero que ele passe um array, nesse array vai ter um índice, daqui a pouco eu passo o valor desse índice, e ele vai passar um body com essas informações, com carry, um body, um array, com carry e tudo mais, e esse fielse aqui, é exatamente esse mesmo valor, então eu estou garantindo que ele está passando esse valor, vocês garantem o que?

**[01:53]** Eu não vim aqui e coloquei um filter com uppercase, eu vim aqui e coloquei esse filter com alguns suffix no final, então eu estou garantindo o comportamento individual desse cara, isso é o que é importante nisso, então beleza, estou garantindo que está passando os valores exatamente como tem que ser, deixa eu copiar aqui o nome do nosso índice, que é este carinha daqui, maravilha, então eu espero que esteja realmente passando isso aqui como parâmetro pro nosso método search, e passando isso como parâmetro eu recebo um array vazio, e aqui eu estou validando o nosso array vazio, beleza, vamos ver se o nosso dispositivo está passando certinho, bota aqui, já falhou, vamos ver por que, vamos aqui, search index, vamos ver o que está errado, uma outra verificação que eu vou deixar aqui é, posso utilizar o once, para garantir que chamou uma vez, ou particularmente eu prefiro o times, eu garanto que chamou uma vez, já temos mais um outro tipo de retorno, para saber se realmente está chamando esse cara, ou seja, nosso método search, não outro método, vamos ver aqui, o nome chamou ele, agora entender o que tem aqui de errado, então como que a gente vai divulgar isso, eu vou vim aqui, posto na nossa implementação mesmo, onde a gente está testando, e vou vim nesse parâmetro, e vamos testar o que ele está passando aqui, vou dar um dd aqui mesmo, bota aqui o nosso search novo, veja só o que está passando, um index, um index recebe um array de index, não precisava desse

**[03:37]** index dessa forma, podia só passar um index e já ia recebendo o valor direto, perceba a nossa implementação, embora funcione o elastic search, ele consegue, você se considera esse index duplicado, está funcionando, mas não está interessante, não é o ideal, não é assim que o elastic search espera os dados de forma correta, embora ele é inteligente para entender esse index aqui duplicado, então o que eu posso fazer aqui, está vendo que eu estou criando um index aqui, passando um index aqui, não faz sentido, eu posso simplesmente deixar assim, assim já funciona, bota aqui de novo, agora sim, agora ficou correto, é assim que o elastic search precisa desses dados, passar um índice, ok, então veja que na nossa estratégia a gente conseguiu pegar um erro, embora funcionou, mas é um erro, e agora basta vir aqui, remover o nosso debug, bota de novo, e passou, então a gente está garantindo que chamou pelo menos uma única vez, o elastic chamou só uma única vez, e passou aqui nossos parâmetros de forma correta, então se eu presentar aqui, para garantir que realmente está funcionando, é importante a gente ver os testes falhando, dá mais segurança, o próprio Martin Fowler fala isso, ele gosta de ver os testes falhando, olha só, falhou, perfeito, falhou justamente porque os parâmetros não deram match, agora vamos ver todos passando para ficar legal, e passou com sucesso, é isso aí, e bora para a nossa próxima aula.

---

← [Unit test no repositório de categories findall](../m09-infra/f339-m09-a11-unit-test-no-repositorio-de-categories-findall.md) · [Testar repositório de categoria findone](../m09-infra/f339-m09-a13-testar-repositorio-de-categoria-findone.md) →
