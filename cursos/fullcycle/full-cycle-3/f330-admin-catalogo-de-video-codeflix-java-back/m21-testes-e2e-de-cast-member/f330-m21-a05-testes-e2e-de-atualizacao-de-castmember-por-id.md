---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de cast member"
aula: 5
titulo: "Testes e2e de atualização de castmember por id"
duracao: "06:18"
status: transcrita
conteudo_id: 9289
video_id: "ec06bc0f-b560-4dab-ad7a-05fb8c7af6a5"
temas: []
---

# Testes e2e de atualização de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de cast member](f330-m21-testes-e2e-de-cast-member.md)

← [Testes e2e de get de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a04-testes-e2e-de-get-de-castmember-por-id.md) · [Testes e2e de delete de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a06-testes-e2e-de-delete-de-castmember-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer o update do Cast Member, né, end-to-end. Então, bora lá. Vamos fazer o seguinte primeiro, eu vou... deixa eu ver aqui, eu vou trazer este aqui, copiar e colar, né, que é o do Get, trazer ele aqui pra baixo porque ele vai ser muito útil. Beleza, até aqui então a gente fez o mock e a gente criou o Cast Member. Agora, na verdade é o seguinte, nem precisamos desse cara, a gente vai usar só o segundo cara aqui, que ele vai setar um nome totalmente genérico, e a gente vai receber o ID de volta e a gente vai setar um outro nome e um outro type pra ele.

**[01:00]** Só que como esse é um cara de update, vamos fazer na mão mesmo. Por quê? Porque pra gente ter certeza de que ele foi de fato autorizado com sucesso e de que eventualmente não colidiu um mesmo valor. Então vamos colocar o Vin Diesel como ator e vamos criar ele aqui, e o Vin D como diretor. E aí ele vai mudar pra esse daqui. Beleza, aqui então a gente ao invés de dar o retrieve a gente vai ter o Update Acast Member. Esse cara ele não existe, né, então vamos precisar criar, deixa eu ver qual que a gente tem aqui.

**[01:45]** Update Acast Member, a URL aqui também, Cast Member ID, e aqui tem o Update Request Direto, mas na verdade esse cara a gente vai instanciar aqui. Vamos fazer aqui diferente, vamos fazer igual o nosso querido Creation, porque esse cara ele tem poucos atributos, então a gente pode fazer dessa forma. Então final, a gente vai dar aqui já um instance direto, ele tem alguma coisa aqui, deixa eu ver, não tem né, então New Cast Member Request, aName, aType, e que mais que a gente tem?

**[02:43]** Ah tá, é que eu tô usando o cara errado, é Update Cast Member Request, perfeito. O que ele tá falando aqui? Return is never used, excelente, a gente ainda realmente não tá usando. Então a gente vai Update Acast Member, passando o ID, passando o Name, passando o novo Type, e aí a gente vai UnexpectedStatus.isOK. Beleza, aí a gente vai chamar agora o Retrieve Acast Member, passando o ID, FinalVar, ActualMember, e aí sim a gente vai fazer a verificação desse cara, e garantir que tá tudo ok. Perfeito? Além disso, vamos fazer também um teste cenarinho infeliz, igual a gente fez lá pro Create, a gente vai fazer aqui também.

**[03:33]** Então isso aqui vai morrer. E aí no Name a gente vai passar uma String vazia. Ele já vai retornar esse erro aí. E aí aqui a gente vai usar o JSONPath.errors.hasSize1 e JSONPath.hasErrors0.message Deixa eu copiar a mensagem lá em cima do Create aqui, peraí.

**[04:37]** Vamos passar esse cara lá pra baixo. E colocar aqui. Tô de bola, então vamos rodar o teste agora. Fizemos dois testezinhos, o cenário feliz e o cenário infeliz. E se eu não me engano nos outros End-to-End eu acho que a gente não usou o Retrieve aqui pra buscar, a gente usou o repositório se eu não me engano. Só que na verdade esse repositório talvez não seja o ideal pra gente usar aqui. O ideal já que é um teste End-to-End mesmo é usar o Retrieve. Então garantir que a gente criou, que a gente atualizou e que a gente recuperou tudo de maneira End-to-End.

**[05:24]** Vamos ver o que esse treated error aqui falou. Ah tá, obviamente é porque um é NotNull e um é NotBlank. NotEmpty. E eu coloquei aqui NotNull. NotNull. Vamos rodar só esse teste agora pra garantir que ele tá passando corretamente. Mas é isso, já praticamente foi mais um testezinho e vai faltar o de Delete por ID. Vamos lá, vamos lá. Retrieve, ok, perfeito.

**[06:12]** Então agora ele passou. Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e2e de get de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a04-testes-e2e-de-get-de-castmember-por-id.md) · [Testes e2e de delete de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a06-testes-e2e-de-delete-de-castmember-por-id.md) →
