---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Categoria"
aula: 6
titulo: "Ativar e Desativar Categoria"
duracao: "08:26"
status: transcrita
conteudo_id: 7578
video_id: "9900ea88-0c6a-4e3f-8263-ae10784c76e5"
temas: []
---

# Ativar e Desativar Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Categoria](f336-m03-dominio-categoria.md)

← [Continuando a Validação da categoria](../m03-dominio-categoria/f336-m03-a05-continuando-a-validacao-da-categoria.md) · [Update da categoria](../m03-dominio-categoria/f336-m03-a07-update-da-categoria.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bem? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. E bom, na última aula a gente deu prosseguimento ali nas questões de validação, no mínimo de caracteres, máximo de caracteres, etc. E nessa aula a gente entra naquela parte onde, digamos que hipoteticamente, na nossa situação hipotética aqui, os stakeholders, o pessoal do negócio pediu para ter um habilitar e desabilitar das categorias. Então, a gente precisa fazer isso aí e pensando mais ou menos no comportamento que vai ser feito, vai ter um método para habilitar e um método para desabilitar a categoria, beleza? Isso basta aí pra gente, pra gente já conseguir ir na frente e implementar os use cases para esses carinhas de habilitar e desabilitar, que na verdade vai ser meio que junto com o editar, mas a gente vai fazer aqui a entidade ter esses comportamentos, beleza? Então vamos lá. Deixa eu só tirar esse espacinho branco que ficou aqui da outra vez e vamos então com... seguindo a mesma estrutura, porém a gente vai fazer um hiper desabilitar. O que eu vou fazer vai ser pegar um carinha aqui que eu já estou instanciando e está dando certo. Esse aqui, instantiate aqui, ele instancia uma categoria válida. Então, a princípio, é isso que a gente precisa. Na verdade, vamos pegar esse aqui que eu passo um booleano pra ativar e desativar.

**[01:22]** Então, eu vou pegar esse cara, mas eu vou transformar ele em fact, porque eu quero, quando eu precisar ativar, eu quero criar um cara que comece desativado, pra eu ativar e ver se ativou. E quando eu quero desativar, eu quero criar um cara que seja ativo, pra eu desativar e ver como ficou. Ok? Então vamos seguir usando esse carinha aqui, que esse carinha já tem um construtor melhorzinho. Eu vou tirar esses carinhas aqui porque vai ser um fact agora. Eu vou fazer um teste por método, mas vamos começar com o desativar. Fact. Ok. Display name, vamos colocar aqui. Na verdade, vai ser um activate. Activate. Pra ativar. Activate. Apenas.

**[02:13]** Tá vermelhinho porque não recebe parâmetros. Ok. Então, aqui ok, pra estanciar uma categoria válida. Beleza, tudo certo até aqui. E, na verdade, eu não preciso mais dessas validações. Eu só preciso validar se ele desativou. Essas validações já estão sendo feitas ali naquele teste de senhora, que a gente copiou mesmo. Então, eu só preciso ver até aqui. Bom, eu vou estanciar uma categoria, ok, e vou passar aqui que ela é válida, que ela está ativa. True. E, logo na sequência, eu vou chamar o método que a gente falou, que vai ser o category. Na verdade, esse aqui não vai ser o activate. Pode ser o activate sim. Vamos lá, então. Na verdade, eu vou começar com ele falso. Então, vai começar com o desactive falso. E aí, eu dou aqui o activate. E, após o activate, é para o category isActive ser true. Ok. Bom, na verdade, eu não preciso fazer assim. Eu posso fazer assim. True. E ele já testa se é true ou isActive.

**[03:21]** Por que? Eu dei um activate. Tem que ser true. Então, bom, não está nem rodando, né. Então, a gente já sabe que o nosso teste está vermelho aí. Está no red, né, porque ele está passando. Vamos implementar para ele passar. Ok. Bom, aqui é só para a gente não perder o costume. Então, eu venho aqui, vou tentar rodar e vou ver que está dando erro. Então, não está passando. Seguindo o Robert Martin, não rodar, não buildar é um erro. Então, vamos lá. Vamos aqui na nossa categoria. E aqui, então, a gente precisa implementar o activate. Vamos colocar aqui. Ah, também só fingindo, o validate, ele ficou público. Na verdade, ele é privado, né.

**[04:08]** Somente esse carinha vai usar ele. Ok. E, bom, então, vamos implementar o activate. Activate. O activate pode ser void mesmo, porque ele só vai executar ali. Activate. E, bom, quando eu passo o activate, eu quero que o isActive fique true. Ok. E eu preciso rodar o validate novamente, porque sempre que eu altero o estado ali da minha entidade, eu preciso rodar o validate para verificar eventuais invarianças, eventuais restrições, eventuais, para ver se está tudo consistente ainda, se o estado continua íntegro, né.

**[04:53]** Porque pode ser que, poxa, se eu ativar e outra variável estiver de tal maneira, o estado vai ficar inconsistente. E aí, isso pode acarretar, o estado inconsistente tem que acarretar um exception, tem que acarretar um erro aí. Seguindo o modelo que a gente está seguindo de sempre, ter o estado consistente da entidade. Ok. Então, aqui eu já dou o activate true, né, isActive true, na verdade, e já passo o validate para ele repassar validando tudo. Aí você pode falar, ah, mas aqui não estou validando nada, né, de estado e não precisaria. Ok, não precisaria, mas amanhã, quando crescer, quando tiver mais métodos, quando tiver mais lógica, pode ser que tenha. Então, é legal eu, sempre que eu faço um método que muda o estado da minha entidade, da minha raiz de agregação, enfim, eu rodo o validate novamente, beleza. Então, ok, validate rodando novamente, o activate agora está ok. Em tese, nosso teste é para passar. Vamos tentar.

**[05:57]** E boa, passou, ok. Todos passaram, né. Então, activate funcionando. Ah, bom, nosso próximo carinha, com certeza a gente vai precisar, vai ser o desativar, né, que assim como alguém pode ativar uma categoria, também vai ser necessário ter um desativar. Então, vamos copiar esse mesmo carinha aqui e vamos fazer o teste do deactivate. Aqui vai ser activate e a gente vai ter o deactivate, que é o desativar, ok. E bom, beleza, então, vai ser a mesma coisa, porém, eu vou instanciar um carinha válido, true, e vou dar o deactivate.

**[06:45]** E após dar o deactivate, esse carinha tem que ser falso. E vamos acessar, então. Bom, o teste não vai passar, como a gente já sabe, porque a gente quebrou, nem existe esse método, né. Então, vamos lá, na nossa categoria, vou dar o F2 aqui, né, para gerar ele lá, activate, e agora vamos implementar o deactivate, que em tese vai ser muito parecido. Vou até dar um Ctrl C aqui nele, e vai ser deactivate, que o inactivo, então, fica o falso aqui, e ele faz a realização exatamente igual ao outro. Ok, eu venho no Test Explorer, então, vou testar todos, para ver se está tudo ok até aqui. E está lá, passando, beleza.

**[07:32]** E bom, estamos aí, andando com a nossa entidade de raiz de agregação categoria, e bom, a gente está quase aí no final dela, e se a gente for ver aqui, a gente colocou private nas propriedades, né, então, não dá para alterar esse estado de fora da entidade, é o ideal, somente internamente da entidade, porém, a gente só precisa ir para o construtor, onde a gente instancia, coloca os valores, porém, a gente não tem nenhuma maneira de alterar os dados, por enquanto. E algo, com certeza, a galera que vai operar o sistema vai fazer, é editar categorias, eventualmente vai precisar editar, corrigir, coisinhas assim, então, a gente precisa de um método também para alterar o estado ali, e vai ser isso que a gente vai trabalhar na próxima aula. Beleza, espero que você tenha gostado de mais essas features, mais esses testes aí, está bem legal, seguindo o TDD, né, e bom, espero que você tenha gostado dessa aula, e até a próxima aula, beleza, abração, hein, até lá.

---

← [Continuando a Validação da categoria](../m03-dominio-categoria/f336-m03-a05-continuando-a-validacao-da-categoria.md) · [Update da categoria](../m03-dominio-categoria/f336-m03-a07-update-da-categoria.md) →
