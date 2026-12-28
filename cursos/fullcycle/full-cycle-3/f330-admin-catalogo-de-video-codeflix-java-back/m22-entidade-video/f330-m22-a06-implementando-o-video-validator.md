---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 6
titulo: "Implementando o video validator"
duracao: "05:20"
status: transcrita
conteudo_id: 9373
video_id: "a033d865-df8d-48d8-8618-50aa633097d0"
temas: []
---

# Implementando o video validator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [TDD das validações de video](../m22-entidade-video/f330-m22-a05-tdd-das-validacoes-de-video.md) · [TDD do comportamento de update do video](../m22-entidade-video/f330-m22-a07-tdd-do-comportamento-de-update-do-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o Video Validator, né, então bora lá. A gente já fez o TDD aqui, né, com os nossos métodos de teste, então agora a gente precisa implementar de fato o Validator porque ele ainda não existe. Então vamos criar aqui Video Validator dentro do nosso domênio de vídeo. Então, tá vendo como eu falei que começa a ter vários vídeos de vídeo? Se eu não tivesse colocado o áudio na frente ele ia ficar meio estranho, porque ia ser muito vídeo, ia ficar meio perdido aqui. Ainda depois tem o Gateway, né, então ficou bom assim. Esse cara, igual os outros, ele vai estender de Validator, então ele precisa implementar o método Validator e ele precisa de um construtor protegido.

**[00:48]** Aqui no construtor dele ele vai receber o ValidationHandler e uma instância do vídeo que é o que ele vai validar. Além disso a gente vai assinalar esse vídeo para uma propriedade, para um atributo da nossa classe para que a gente possa validar ele lá embaixo. Beleza, a gente vai precisar também de algumas variáveis estáticas de configuração, como por exemplo TitleMaxLength que é 255, DescriptionMaxLength que é 4000.

**[01:34]** Perfeito, no Validate a gente vai trazer aqui os nossos carinhas, vamos copiar o do gênero aqui mesmo na caruda, só o método, esse método aqui para facilitar um pouco. Então vamos trazer ele para baixo, o nome dele não é Name, é Title, e aqui é Video.GetTitle, e aqui eu vou renomear para Title. E aqui vai ser TitleMaxLength e o NameMinLength que no caso, como a gente não vai ter, é no mínimo 1, então nem precisa validar esse cara, porque a gente já valida aqui se está blank ou se está nulo.

**[02:30]** Se for maior que o MaxLength, a gente lança esse erro aqui. Perfeito, então CheckTitle, a gente vai fazer um parecido para a descrição, então GetDescription, e aqui vai se chamar Description. Se for nulo não pode, se for blank não pode, e se for mais que DescriptionMaxLength, ele também vai retornar um erro. Perfeito, agora a gente vai para os dois últimos, que é LaunchedAt, que esse é mais simplificado, então é apenas se for nulo, GetLaunchedAt, não precisa do return porque ele só vai ter esse statement.

**[03:38]** Então, LaunchedAt should not be nulo, e GetRating, vamos adicionar esses caras aqui, CheckDescription, CheckRating, CheckLaunchedAt. Perfeito, agora vamos até o nosso VideoValidatorTest, ele parou de quebrar, vamos rodar todos os nossos testes. E, opa, alguns quebraram aqui, porque eu esqueci de mudar o nome, então não é Name, é Title. Vamos ver isso aqui, ah tá, todos esses caras acabou vindo do outro teste como Name, e passou.

**[04:35]** Todos eles são Title. Vamos rodar de novo, DomainException, but nothing was thrown. Quantos caracteres tem esse aqui? Bom, acho que o trim fez com que ele tivesse menos caracteres, dupliquei essa linha aqui, tanto faz o texto, na verdade, então vou deixar duplicado mesmo, é pra ter mais caracteres mesmo, e agora todos os nossos testes passaram com sucesso. Então, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [TDD das validações de video](../m22-entidade-video/f330-m22-a05-tdd-das-validacoes-de-video.md) · [TDD do comportamento de update do video](../m22-entidade-video/f330-m22-a07-tdd-do-comportamento-de-update-do-video.md) →
