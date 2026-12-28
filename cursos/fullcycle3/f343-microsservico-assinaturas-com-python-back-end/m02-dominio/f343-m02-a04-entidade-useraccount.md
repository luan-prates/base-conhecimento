---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "Dominio"
aula: 4
titulo: "Entidade UserAccount"
duracao: "07:22"
status: transcrita
conteudo_id: 15763
video_id: "56fa4289-8b05-4caf-8507-3237ff77acf3"
temas: []
---

# Entidade UserAccount

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [Dominio](f343-m02-dominio.md)

← [Testes ValueObject](../m02-dominio/f343-m02-a03-testes-valueobject.md) · [Create Regular Subscription](../m02-dominio/f343-m02-a05-create-regular-subscription.md) →

## Transcrição

**[00:00]** Vamos lá pessoal, bem simples agora criar a nossa entidade UserAccount. E para ficar um pouquinho diferente, vamos tentar fazer utilizando o TDD. Faz tempo que a gente não faz essa abordagem de escrever o teste primeiro. E vamos lá então. Eu vou primeiro começar aqui com TestUserAccount. E saber digitar primeiro, né? Então vamos lá. Então primeiro vou ter aqui, test create user account. Melhor, test create valid user account. E aí, o que o nosso user account tem que ter? E a M user ID, eu tenho quase certeza que é um UUID, que vem do Key Cloak, mas como é um external provider, a gente não pode ter 100% de certeza. E como esse dado vai vir, no formato que vai vir, eu vou colocar uma string, tá bom?

**[00:47]** se a gente tiver certeza, não, que eu sempre vou estar utilizando o keycloak ou um provider que sempre me fornece um UUID então beleza, você pode colocar set page, mas como eu não tenho certeza, eu vou deixar como string, então a princípio eu vou ter aqui, userAccount igual userAccount e aí vamos lá, vai ter name, não, primeiro é IAM, userID string name test user, ótimo e mail, aí vamos colocar aqui um test arroba user.com e billing address que vai ser o que? vai ser um address, que vai ter, vamos ver se eu lembro de todos, ah, ele vai preencher aqui para mim, perfeito, Street, City, State, tá, então rua, cidade, estado, perfeito, Postal Code eu vou trocar para Zip Code e Country, exatamente isso, eu já ia olhar minha colinha, nem precisei, então eu vou criar um endereço, basicamente precisa desses cinco componentes, tá bom?

**[01:46]** É a rua, digamos assim, né? A cidade, o estado, o zip code e o país. E mais uma vez, isso aqui, você pode criar sua lista de country.usa, mas pro nosso caso, não acho que é necessário, tá bom? Inclusive vou colocar aqui, ó, BRL. Eu acho que é BRL que se fala Brasil ou é BRA. Enfim, vou deixar BRL. Você sabe que é o nosso brasa aqui. Então, tá tudo certo. Então, eu tô criando o User Account que, a princípio, é válido, né? Então, se eu rodar esse teste, o que vai acontecer? Vai dar um monte de erro. Vai falar que o User Account não tá definido. Então, vamos começar definindo ele. Vamos lá. From UserAccounts. Import UserAccounts. E address também, tá?

**[02:34]** Já que é um value object de UserAccounts mesmo. Eu vou deixar aqui no próprio arquivo. No mesmo arquivo de UserAccounts, tá bom? E é claro que a gente vai ter que criar esse arquivo. Vamos lá. Criar direitinho. User account. Tudo certo. Ok. Plus user account base. Opa. Entity. Isso é uma entity. Ok. Então vou deixar assim por enquanto. Vamos importar a entity. Import entity. Beleza. E a gente também vai ter o nosso value object. Que é o plus address. E ele vai ser um value object, tá bom? Endereço, quase sempre vai ser um value object. E aí aqui eu vou copiar o que eu tava colocando aqui, pra garantir que eu tô seguindo direitinho. Vamos lá, então street vai ser uma string, beleza? City vai ser uma string beleza, city vai ser uma string também state uma string, zip code uma string e country uma string também, tá bom?

**[03:35]** não vou ficar me preocupando em fazer uma enumeração ou qualquer coisa do tipo e vou assumir que, opa aqui tá errado, address com dois d's, tá? quem quer que esteja, ou seja, para o que esse valor for utilizado, seja por um sistema de pagamento ou alguma coisa assim, o sistema de pagamento que vai me retornar o erro. Lembra que é isso que é o billing address, né? É o endereço de cobrança. Então, eu vou assumir que se o cara colocar um país que não existe, um zip code inválido, o próprio sistema pagamento vai validar isso para mim. Então não tem porque eu ficar absorvendo essa lógica que não é core do meu negócio. Eu delego isso e não me preocupo com esse tipo de validação, só em passar os valores necessários na minha requisição para esse sistema de pagamento. Perfeito, e seguindo aqui a gente vai ter o user account com esses quatro atributos.

**[04:22]** Então eu tenho IAM user ID, que eu falei que vai ser uma string por enquanto, ok? E aqui você pode tomar uma decisão de, por exemplo, aceitar que isso seja none também. Caso você queira e quer não, mesmo que eu não consiga criar usuário no Gclouk, eu quero continuar com a criação da minha instância. Eu não recomendo, eu acho que a criação do usuário no Gclouk é muito importante para o nosso sistema, mas só comentando aí dessa possível alternativa. Name vai ser também uma string e email vai ser um email address. E se você perceber, o próprio PyDantic tem isso, ou é email str, eu acho. Import, beleza, do PyDantic, olha que legal. Mas tem um detalhe, se você olhar na documentação do próprio Pydentic aqui, tem o e-mail string como string type, e ele fala que precisa instalar o e-mail validator.

**[05:12]** Então eu vou só vir aqui, pip install e-mail validator. Vamos ver. Perfeito, está instalado. E agora podemos seguir. Então basicamente ele vai validar para a gente, literalmente um e-mail. Então, a gente não tem, mais uma vez, não tem que ficar se preocupando com validação de e-mail ou coisa do tipo. E o a gente sabe que vai ser um endereço e ele tá dando que não existe porque ele está definido depois, vamos inverter a ordem aqui. Então, aqui vai address e pronto. E eu assumo que para criar o user account eu preciso de todos esses valores, tá bom? Então nenhum deles pode ser vazio, nenhum deles o cara pode passar outra coisa. E mais uma vez vamos validar isso com os nossos testes. Vamos verificar o que acontece aqui agora.

**[06:02]** Passou de primeira, olha só, vamos ver se eu tiro isso aqui por via das dúvidas. Street igual a none, por exemplo. Vamos ver se eu tiro isso aqui por via das dúvidas. Street igual a none, por exemplo. Vamos verificar aqui. Olha só, ele fala que street input should be a valid string. Perfeito. Maravilha. Então, a gente está aqui com o nosso user account sendo criado corretamente. E vamos verificar aqui. User account.id is not known. Mais uma vez, indicando que se eu consigo criar a instância dele, e eu estou falando criar a instância, não é persistir no banco de dados, tá bom? É realmente criar essa instância, ela vai ter um id atribuído a ela por causa da nossa entidade, porque ela é uma entidade. Então, olha só, perfeito, nosso teste está passando como esperado. Se você quiser, mais uma vez, pode tentar outras combinações. Ah, inclusive, vamos verificar isso aqui.

**[06:51]** Vou quebrar aqui o e-mail dele, botar o e-mail inválido. E vou rodar, e você vai ver que olha só, Value is not a valid e-mail address. Perfeito? Então ele ainda avisa como que tem que ser. Então isso é graça aquele e-mail string que a gente colocou lá, tá bom? Enfim, você pode brincar e escrever quantos testes você quiser para validar coisas diferentes. Eu não vou ficar aqui escrevendo vários assim porque acho que não faz sentido. O que importa é que a gente tem agora a nossa entidade usuário, o nosso value object address, que é basicamente utilizado para o billing address aqui do nosso usuário, e acho que a gente está pronto para seguir para a nossa próxima aula.

---

← [Testes ValueObject](../m02-dominio/f343-m02-a03-testes-valueobject.md) · [Create Regular Subscription](../m02-dominio/f343-m02-a05-create-regular-subscription.md) →
