---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 4
titulo: "Testes de integração e implementação do findbyid de cast members"
duracao: "04:42"
status: transcrita
conteudo_id: 8145
video_id: "24b40df8-d72a-4e2c-ab12-5126acbbc6e9"
temas: []
---

# Testes de integração e implementação do findbyid de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [Testes de integração e implementação do insert de cast members](../m17-infra-de-cast-members/f338-m17-a03-testes-de-integracao-e-implementacao-do-insert-de.md) · [Testes de integração e implementação do findall de cast members](../m17-infra-de-cast-members/f338-m17-a05-testes-de-integracao-e-implementacao-do-findall.md) →

## Transcrição

**[00:00]** Continuando então, o que nós vamos fazer agora? A gente vai testar, justamente, testar e implementar o nosso FindById. Ele tem dois casos. Tem um caso onde eu passo, por exemplo, um ID inválido, um Cast Member ID inválido, e tem o caso também que é onde eu vou passar o ID válido. Então tem duas situações diferentes que justamente a gente tem que testar isso. Eu vou testar justamente, primeiramente, o Not Found, ou seja, onde a nossa camada de infelizmente tem que estar mais cedo. Vamos criar um novo teste aqui, public func test comate de FindById NotFound. Nós vamos passar um valor fake, justamente, para o nosso FindById.

**[00:46]** Então eu pego o nosso FindById, que é o que nós vamos testar agora, e nele eu vou passar um valor fake, com fakeId. Logo, ele tem que instalar um exception. Então como que eu garanto que ele instale um exception? Eu passo um dist, aspect, exception, e qual exception a gente espera? Ele vai instalar o NotFound, exception, que está lá no nosso domínio. Se eu rodo agora, obviamente vai falhar, porque eu não estou instalando a exception ainda. Rodo aqui, falhou, justamente porque não instalou a exception. E agora na nossa implementação, eu vou fazer instalar a exception. Então o que eu faço? Eu pego o nosso model, utilizo o metafind, ele me retorna NULL caso eu não encontre. Se ele não encontrar, ou seja, se ele não encontrar isso aqui, retorna NULL, eu vou instalar o nosso exception. Então o que eu faço? INCLUDE NULL NOT FOUND EXCEPTION, que é justamente o nosso exception lá do domínio. Passando aqui, por exemplo, castMember, eu vou escapar aqui o ID do castMember, NOT FOUND, perfeito. Vou ver por que está dando erro aqui. Está

**[02:35]** zoando mesmo. Vou rodar aqui para ver se tem algum erro mesmo. Rodo aqui e está passando, perfeito. Então a gente já testou o primeiro caso. Eu vou escolher o botão normal. Se encontrou, nós já temos aqui o dado, eu vou chamar também de dataDB, para seguir o mesmo padrão ali. Eu pego, reparo ele com o nosso CONVERT TO ENTITY, ou seja, vai converter esse dado aqui para a entidade, que é justamente o tipo que ele espera. E perfeito. Agora então nós vamos testar o segundo caso, onde realmente encontra o registro, ou seja, realmente existe esse registro no banco. Vamos testar o nosso FIND BY ID. Não espera o exception agora, pelo contrário, agora eu tenho que criar um castMember no banco. Para criar um castMember novo, a gente utiliza o nosso castMember, que é justamente o nosso MODEL, SECTOR, a dessa peça criada, CRATE, vai criar um registro novo banco. Beleza. Então agora eu passo um ID válido, um ID que eu sei que realmente existe no banco, mas não sei o que é a nossa resposta. E o que a gente pode fazer? Eu verifico se realmente está retornando, por exemplo, o castMember correto. Eu passo aqui, por exemplo, INDICES, ASSETS, EQUALS, EQUALS, o que é esperado?

**[04:01]** É esperado que retorne um castMember com eixo válido aqui, ou seja, eu comparo o ID, e eu vou comparar também o NAME. O que sai de aqui é um SPIN, que aqui retorna a ENTITY, que é o nosso repositório, ele retorna uma ENTITY. Então o castMember que foi inserido no banco, agora eu vou verificar o NAME, e eu verifico se o responso que ele me deu, bate com o NAME que ele retornou. Realmente ele está retornando os dados corretos também. Beleza, deixa eu rolar o teste agora, e está passando certinho, de primeira. É isso aí, e bora para o nosso próximo teste.

---

← [Testes de integração e implementação do insert de cast members](../m17-infra-de-cast-members/f338-m17-a03-testes-de-integracao-e-implementacao-do-insert-de.md) · [Testes de integração e implementação do findall de cast members](../m17-infra-de-cast-members/f338-m17-a05-testes-de-integracao-e-implementacao-do-findall.md) →
