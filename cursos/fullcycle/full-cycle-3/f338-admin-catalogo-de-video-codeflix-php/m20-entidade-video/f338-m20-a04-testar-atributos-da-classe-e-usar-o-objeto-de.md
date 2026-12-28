---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 4
titulo: "Testar atributos da classe e usar o objeto de valor de uuid"
duracao: "07:01"
status: parcial
conteudo_id: 8204
video_id: "59ddbe76-544a-4908-a97c-b39973769375"
temas: []
---

# Testar atributos da classe e usar o objeto de valor de uuid

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Definindo os atributos da entidade de vídeo](../m20-entidade-video/f338-m20-a03-definindo-os-atributos-da-entidade-de-video.md) · [Testar e adicionar id das categorias na entidade de vídeo](../m20-entidade-video/f338-m20-a05-testar-e-adicionar-id-das-categorias-na-entidade.md) →

## Transcrição

> A legenda da plataforma termina em 02:58 de 07:01. O restante está pendente.

**[00:00]** Então, antes de continuar com a modelagem da nossa entidade de vídeo, o que a gente pode fazer? Eu vou testar, então, alguns pontos, como por exemplo, o id aqui em si, ele tem pontos bem importantes. Neste caso aqui, eu já estou passando o id, mas tem outros casos que eu simplesmente não vou passar o id, porque o id não tem que ser um parâmetro obrigatório. Neste caso, quando eu não passo o id, a nossa própria entidade tem que gerar um id, do tipo id, e me devolver esse valor. Então, são pontos extremamente importantes. Mas, antes de fazer essa verificação do id que eu acabei de mencionar, eu vou verificar se eu consigo ter acesso às propriedades. E eu vou fazer a mesma linha, ou seja, ter a mesma linha de indício que a gente fez nas outras entidades. A gente até tem um tweak que faz isso, fica bem fácil. Eu vou fazer o problema de errar, ou seja, eu quero pegar aqui o id.

**[00:46]** Então, para o id, eu vou fazer um assertEquals. AssertEquals, o que é esperado? Eu espero que o id que ele me devolva tenha este valor aqui, justamente o id que eu passei, então isso ficou esperado. E o que eu tenho? Eu pego minha entidade, e na entidade vai ter um método id, que já me devolva o id com um tipo diferente. Não o tipo id. Se eu simplesmente fazer id, ele me devolver o tipo id. No caso, eu quero verificar se ele é com este valor aqui. Obviamente, eu podia também pegar do próprio id e verificar com este valor aqui, mas tem instâncias diferentes, então não daria problema. Eu vejo que está dando erro. Primeiro ponto. E eu vou verificar aqui. Eu vou verificar se o name que ele está me devolvendo, ou seja, o title, parte com este title daqui.

**[01:35]** Passo a entidade. Vejo que vai dar erro. Não está dando erro porque deu erro em cima, mas eu não tenho acesso à propriedade title justamente por ela protegida, e assim tem que ser. Porque senão depois eu conseguiria acertar algum valor nela sem passar pelo nosso construtor. E depois vai auto-se validar, ou seja, essa entidade vai se auto-validar, vai ter validações. Dessa vez, utilizando um padrão mais avançado, que é o NodeFace e o Partner. A gente vai ver isso depois. Então, eu vou fazer passar este teste. Onde é que você roda aqui? Vai falhar, e tem que falhar mesmo. Maravilha. Falhou os dois. Todos os exercícios que a gente fez. Para resolver isso, é bem simples, a gente já tem uma trait que resolve este caso. Vamos utilizar a nossa trait. Nunca lembro o nome dela.

**[02:22]** A nossa trait chamada methods-magicos-trait. Volto aqui, rodo o teste de novo, e passou. Maravilha. E já vamos resolver então a questão do ID. Porque agora, neste caso aqui, eu posso testar todos os atributos, se eu quiser. Vou testar tudo aqui. Vou fazer este teste. Para verificar se estes valores não foram violados. Coisa que é difícil. Então, vou verificar se o nosso... ...

---

← [Definindo os atributos da entidade de vídeo](../m20-entidade-video/f338-m20-a03-definindo-os-atributos-da-entidade-de-video.md) · [Testar e adicionar id das categorias na entidade de vídeo](../m20-entidade-video/f338-m20-a05-testar-e-adicionar-id-das-categorias-na-entidade.md) →
