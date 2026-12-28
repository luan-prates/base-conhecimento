---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 11
titulo: "Testes integrados do método deletebyid do gateway de categoria"
duracao: "03:17"
status: transcrita
conteudo_id: 8426
video_id: "61fb2c26-1d74-4c89-8acc-9e715e8a8820"
temas: []
---

# Testes integrados do método deletebyid do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Implementando o método update do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a10-implementando-o-metodo-update-do-gateway-de.md) · [Implementando o método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E nessa aula a gente vai implementar o TDD, o teste do deleteById. A gente já fez o create, fizemos o update, com todos os assertions aqui. E agora a gente vai fazer o nosso querido deleteById, beleza? Então, vamos lá. Eu vou copiar esses caras aqui. Ou melhor, como a gente não vai aproveitar tanto, eu vou gerar um método novo. public void given a pre-persisted category when tried to delete it should delete category.

**[00:53]** E aí a gente pode também colocar given a pre-persisted category and valid categoryId. Porque depois a gente vai fazer um teste passando uma categoria inválida. given a invalid categoryId should delete, sem erro. Bom, o que a gente vai fazer aqui então? Primeiro de tudo, o padrão. Vamos gerar uma nova categoria. Como a gente não vai fazer assert, então a gente pode colocar só as informações mais base mesmo.

**[01:38]** Filmes, category, final var, beleza? Então aqui as informações mais básicas. Agora a gente vai fazer isso aqui que a gente fez aqui em cima. Assert 0, save and flush, assert 1. Pra garantir que agora ele é um cara. E aí a gente vai chamar o nosso categoryGated.deleteById passando em category.getId. E aí depois a gente vai verificar que no banco a gente não tem mais nenhuma informação. É simples assim. Pra esse cenário de baixo, que é o inválido, a gente nem precisa cadastrar antes.

**[02:26]** A gente também não vai salvar nada. A gente só vai passar aqui um categoryId from invalid. E a gente vai acertar que não lançou nenhuma exceção e que ele continuou com nenhuma informação no banco. Importante. Vamos rodar os nossos testes. Vou rodar todos da classe porque como a gente criou dois, ele vai quebrar esses dois. Beleza. Ah tá, esse aqui ele não quebrou porque de fato a gente não tem nada. Não tem implementação e também não tem nada aqui. Mas tá tudo bem. E na próxima aula a gente vai implementar de fato o método deleteById. E garantir que esses testes voltem a passar corretamente.

**[03:14]** Então vejo vocês na próxima aula.

---

← [Implementando o método update do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a10-implementando-o-metodo-update-do-gateway-de.md) · [Implementando o método deletebyid do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) →
