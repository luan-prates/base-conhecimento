---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 12
titulo: "Testar se update esta retornando null"
duracao: "04:50"
status: transcrita
conteudo_id: 13197
video_id: "174e6f86-449c-4f45-9a4f-7819cc93e1f1"
temas: []
---

# Testar se update esta retornando null

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testar o delete](../m09-camada-de-infra-de-planos/f340-m09-a11-testar-o-delete.md) · [Testar se update esta funcionando](../m09-camada-de-infra-de-planos/f340-m09-a13-testar-se-update-esta-funcionando.md) →

## Transcrição

**[00:00]** Continuando, eu vou abrir então aqui o nosso repositório Vou dar aqui o zoom Aqui o nosso plano repositor Nele aqui então, a gente já testou esse delete Testou as possibilidades aqui, ok Agora então a gente vai testar o nosso update Certo? Vamos começar a brincadeira com esse cara Vamos abrir aqui o nosso teste O command P Repositor test A gente vai testar um cenário onde eu passo um ID inválido Aí aqui agora volta aquela estratégia Eu posso retornar um NULL Posso, aí a partir do momento que eu retorno um NULL Está no use case, estou no exception Pode ser, está super válido Ou eu posso também, se eu quiser Por exemplo, simplesmente não retornar um NULL Aí neste caso eu retorno um FALSE E também no use case eu estou no exception Está válido também, nos dois casos é válido Ok Outro cenário possível também Eu posso estar no exception justamente no nosso repositório É assim que a gente fez lá no nosso find Então vamos fazer aqui Test Aí se eu, por exemplo, fosse retornar um NULL aí Eu teria que mudar essa interface aqui Então, por exemplo, eu posso vir aqui Interface E aqui, eu falaria aqui Vamos trabalhar neste cenário onde eu retorno um plano ou NULL Beleza, mudei aqui A partir do momento que eu mudei aqui já começa a dar um erro

**[01:42]** Não está dando erro ainda, mas vai dar Beleza Então o nosso PDG vai retornar NULL Então nesse cenário eu vou falar assim, olha Se não encontrou, retorna um NULL, não precisa estar no exception Vou jogar essa responsabilidade lá para o nosso use case Beleza, então vamos seguir nessa linha Então agora aqui Vou falar aqui TO RETURN NULL WHEN NOT FOUND PLAN Beleza Faz o nosso EXPECT Veja que eu não estou esperando uma exceção nem nada de NULL Aí eu passo um valor fake E o valor retornar tem que ser um NULL Se eu rodar isso aqui, obviamente vai falhar Vou rodar apenas o nosso test aqui O nosso plan repository test Falhou, porque a gente não implementou E agora vamos implementar para passar Aí seguindo a risca aqui do TDD O que a gente pode?

**[02:40]** Não precisa fazer funcionar, faz simplesmente passar Faz com RETURN NULL Aqui Opa, não falhou Não passou, vamos ver porque Deixa eu ver se aqui eu chamei o método certo também O autocomplete ele nem sempre ajuda No update Eu preciso passar O plano, o plano que eu vou atualizar Beleza Vamos criar aqui a nossa entity NEW Eu vou atualizar este plano daqui Eu tenho que sim passar um plano Aí o plano aqui eu vou colocar apenas NAME E a DESCRIPTION Só para criar um plano mesmo Para eu passar aqui no nosso update Beleza Aí a partir desse plano aqui Eu pego a ID dele e ele verifica se essa ID existe ou não No banco, então aqui eu posso simplesmente Passar o plano, não faço um fake Perfeito Agora aqui A gente faz para simplesmente passar Essa é a ideia Passou, não quer dizer que está funcionando certinho, mas passou Ok Porque esse plano não existe no banco Então agora o que eu faço, eu vou fazer a implementação real Vou fazer um RETURN NULL válido Se Verifica se o nosso Model, se não encontrar o model FIND BY PLANO ID Perfeito, é isso aqui que precisa Aí eu faço um RETURN NULL Porque não encontrou Agora sim a implementação real, se encontrou, por enquanto Precisa um RETURN PLANO

**[04:21]** Não atualizei no banco nem nada, ou seja, a próxima funcionalidade não está ok Esse aqui é o Suco do TDB Ok Agora a gente roda aqui, continuou passando Só agora a implementação real, vamos ver Passou bonitinho É isso aí, então aqui já está passando Então agora Na nossa próxima aula Eu vou fazer a implementação Para realmente atualizar Como a ideia nessa aqui é simplesmente Verificar se está retornando NULL Isso aí e bora continuar

---

← [Testar o delete](../m09-camada-de-infra-de-planos/f340-m09-a11-testar-o-delete.md) · [Testar se update esta funcionando](../m09-camada-de-infra-de-planos/f340-m09-a13-testar-se-update-esta-funcionando.md) →
