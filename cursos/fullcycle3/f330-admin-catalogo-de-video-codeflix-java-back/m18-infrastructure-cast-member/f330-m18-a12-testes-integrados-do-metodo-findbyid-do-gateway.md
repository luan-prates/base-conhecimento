---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 12
titulo: "Testes integrados do método findbyid do gateway de castmember"
duracao: "03:54"
status: transcrita
conteudo_id: 9119
video_id: "ff1819cc-0e34-47ca-9b04-4bc3ac54ec5b"
temas: []
---

# Testes integrados do método findbyid do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Implementando o método deletebyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a11-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a13-implementando-o-metodo-findbyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TDD, os testes unitários do FindById do nosso Cast Member MySQL Yately. Então bora lá. A implementação tá aberta aqui, mas a gente não vai usar ela agora. A gente vai vir direto aqui pro teste. Aqui embaixo a gente vai criar dois cenários, public void a, e a gente vai criar o cenário feliz, que é encontrando no banco, e o cenário infeliz, que é não encontrando no banco. Então, given a valid cast member, when calls find by id, should return it.

**[00:52]** E aqui, given a invalid id, when calls find by id, should return empty. Então vamos fazer o seguinte, deixa eu copiar isso aqui. Member saving flush equals one. Beleza. Aí aqui a gente vai mudar, então aqui é o find by id, passando a member.id.getid, e a gente vai chamar o get direto, final var actual member. A gente vai chamar o get, porque a gente espera que tenha de fato aqui alguém, tem que ter alguém. E aí a gente vai trazer isso aqui lá pra baixo.

**[01:43]** Então, vamos trazer ele lá pra baixo, e assinalar esses caras pros nossos queridos, final var expected id. Então esse expected id a gente vai usar aqui, e a gente vai usar lá. Expected name, final var expected name, igual a name, e o final var expected type, igual a type. Aqui a gente vai usar esses caras, expected name, expected type. Bacana. E aí aqui, na verdade é um equals. Member updated get, é igual a actual member updated get.

**[02:29]** Belezinha. Bom, agora a gente vai fazer algo muito parecido aqui pro invalid. A diferença mesmo é que, esse cara aqui não faz, a gente não vai usar, não vai fazer diferença. Então a gente pode passar direto aqui o expected name e o type, beleza. Aqui a gente não vai usar esse cara. O actual member vai ser o optional, e a gente vai fazer um assert false isempt, como o isempt então é o true. Então a gente vai verificar que esse cara vai ser int, porque a gente vai passar um id totalmente inválido, e não nem faz sentido esse cara aqui mais.

**[03:18]** Então, beleza. Bom, vamos rodar aqui os testes, né, garantir que o nosso TDD está quebrando. Um provavelmente vai ser o NoSuchElementException, que é o NoValuePresent, NoSuchElementException, como eu falei. E o outro ele acabou passando porque ele realmente vai retornar o OptionalEmpty. A implementação padrão é isso, o OptionalEmpty. Mas, pro TDD é isso, na próxima aula a gente vai fazer a implementação. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método deletebyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a11-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a13-implementando-o-metodo-findbyid-do-gateway-de.md) →
