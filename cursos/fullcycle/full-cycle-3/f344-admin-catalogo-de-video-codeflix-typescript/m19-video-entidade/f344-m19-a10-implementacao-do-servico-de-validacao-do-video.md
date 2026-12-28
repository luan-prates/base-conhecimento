---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 10
titulo: "Implementação do serviço de validação do video"
duracao: "02:49"
status: transcrita
conteudo_id: 11971
video_id: "a24b1339-fa2d-4d5a-93c4-5ee28de8a130"
temas: []
---

# Implementação do serviço de validação do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Implementando objetos de valores para trailer e video](../m19-video-entidade/f344-m19-a09-implementando-objetos-de-valores-para-trailer-e.md) · [Criando regra de negócio para os campos de upload](../m19-video-entidade/f344-m19-a11-criando-regra-de-negocio-para-os-campos-de-upload.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos a acessar aqui o nosso CodeSafe para sugerir o catálogo. Agora vamos falar sobre validação do vídeo. Nós já falamos bastante sobre validação aqui no curso, sobre formas de validar as entidades e agregar as notification patterns, então vamos lá para o vídeo. Eu não tenho nenhum outro motivo, nenhum outro campo para poder fazer alguma validação aparente, mas a gente já viu como que se faz e também com o Class Validator se torna muito fácil. Além disso, aqui no método Validate, nós temos os fields aqui que podem ser validados de forma completa. Se eu for validar o vídeo, tem ali o title, que é somente o title que eu tenho no momento. A mesma lógica, mas fazendo aqui uma revisão do que a gente poderia validar, o título não tem mais nada aparente. Descrição poderia ter um limite também, esse limite seria acrescentado lá. O ano de lançamento poderia ser uma opção, poderia falar olha, eu estou interessado aqui no ano 1, apesar que isso aqui seria mais algo de sintaxe. Poderia ficar do lado de fora da nossa aplicação, a gente já recebe essa informação já validada na sua sintaxe, mas aí eu poderia colocar aqui o ano que até 2023, mas eu poderia considerar que isso aqui já seria algo também da sintaxe, mas poderia ficar aqui dentro.

**[01:38]** A duração vai ser um inteiro positivo, poderia também, se eu quisesse colocar só para poder garantir que está ok, mas isso a gente acaba garantindo também em sintaxe, algo inerente. O objeto de valor já está validado com rating, aqui são duas informações que eu não tenho nada para poder fazer uma validação nelas, é um booleano, que eu vou receber nos formatos específicos, aí tem os objetos de valores dos uploads e os relacionamentos mais a data de criação. Então, não vejo nenhum outro motivo para poder fazer nenhuma outra validação, então, aqui no caso da criação, eu chamei a validação do title, no change title também a validação do title e aqui embaixo o método validate, da mesma forma que a gente já sabe. Pronto, então, essa validação que nós temos para o vídeo, apesar de várias outras validações estarem acontecendo aqui e vão acontecer lá quando a gente receber requisição com o NEST também, pessoal. Então, vamos seguindo a nossa saga, é isso aí e até a próxima!

---

← [Implementando objetos de valores para trailer e video](../m19-video-entidade/f344-m19-a09-implementando-objetos-de-valores-para-trailer-e.md) · [Criando regra de negócio para os campos de upload](../m19-video-entidade/f344-m19-a11-criando-regra-de-negocio-para-os-campos-de-upload.md) →
