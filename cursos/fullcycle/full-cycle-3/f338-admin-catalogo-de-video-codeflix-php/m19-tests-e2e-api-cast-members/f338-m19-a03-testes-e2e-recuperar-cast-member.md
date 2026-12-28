---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Tests e2e Api cast members"
aula: 3
titulo: "Testes e2e recuperar cast member"
duracao: "02:45"
status: transcrita
conteudo_id: 8156
video_id: "4a71ee26-9803-456e-88c9-b6a01195f7bd"
temas: []
---

# Testes e2e recuperar cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Tests e2e Api cast members](f338-m19-tests-e2e-api-cast-members.md)

← [Testes e2e com filtro](../m19-tests-e2e-api-cast-members/f338-m19-a02-testes-e2e-com-filtro.md) · [Testes e2e cadastrar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a04-testes-e2e-cadastrar-cast-member.md) →

## Transcrição

**[00:00]** Agora, então, nós vamos criar o nosso teste de end-to-end, onde nós vamos recuperar um Cast Member pelo ID. Então, vamos testar os dois cenários. O cenário onde eu passo um Cast Member errado, um ID inválido, eu tenho que retornar um 404, e o outro cenário que a gente tem que testar também é justamente quando eu passo um ID válido. Então, eu tenho que retornar os dados. Justamente os dados do Cast Member que eu quero recuperar. Então, vamos fazer permanente o nosso Not Found. Se você quiser deixar os nomes dos testes aqui com o nome do método, por exemplo, a gente pode testar no Action Index do nosso controller, aqui também é Index, você pode deixar como quiser.

**[00:49]** No caso, eu vou testar no Action Show, no método Show, então eu vou deixar assim. Beleza. Primeira coisa, então, eu vou fazer uma Request, com o verbo ctbget, para o nosso endpoint, vou colocar assim, passando aqui um ID fake, fake ID, então logo, esse response aqui, o status code, é de 404, Not Found, Not Found, e é isso, vamos testar, passou, beleza. Próximo teste então, bem simples esse teste.

**[01:36]** Agora eu vou testar o Show efetivamente, onde eu vou testar agora um Cast Member, deixa eu pegar aqui uma Factor aqui em cima, vou criar apenas um, esse é o que eu preciso para testar, agora eu passo um Cast Member válido, e o status code agora tem que ser de OK, e 200. Eu posso, inclusive, fazer os mesmos que a gente fez aqui, da estrutura, esse daqui. Vou ver se está realmente reparando os dados da forma que eu quero, por exemplo, quando ele encontra, ele repara um data com os dados do Cast Member, então a gente tem o ID, nós temos o Name, temos o Type, temos o RateAt, e acredito que isso é isso, vamos rodar esse teste aqui, e passou de primeira, maravilha, é exatamente o que a gente precisa.

---

← [Testes e2e com filtro](../m19-tests-e2e-api-cast-members/f338-m19-a02-testes-e2e-com-filtro.md) · [Testes e2e cadastrar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a04-testes-e2e-cadastrar-cast-member.md) →
