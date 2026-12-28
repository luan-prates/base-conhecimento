---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio Genre"
aula: 9
titulo: "Recapitulando"
duracao: "03:22"
status: transcrita
conteudo_id: 8289
video_id: "60c4a0ae-b247-465a-a2da-68c2132b5e3c"
temas: []
---

# Recapitulando

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio Genre](f336-m07-dominio-genre.md)

← [Implementando o RemoveAllCategories](../m07-dominio-genre/f336-m07-a08-implementando-o-removeallcategories.md) · [Apresentação do capítulo](../m08-use-cases-genre/f336-m08-a01-apresentacao-do-capitulo.md) →

## Transcrição

**[00:00]** Opa, para a aula pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Essa aula é uma aula rápida, só para a gente recapitular o que a gente fez nesse capítulo. Foi um capítulo relativamente rápido também, então vamos lá. Esse capítulo aí a gente fez a nossa entidade de raiz de agregação de gênero, né? Nossa segunda entidade de raiz de agregação do projeto, na verdade, deste módulo, né? Do Admin do catálogo de vídeos, da API do Admin do catálogo de vídeos. E foi bem legal a gente fazer, né? Relembrando só, entidades, né? É o centro ali da Kinect Architecture, né? A gente vai partir para os use cases no próximo capítulo, mas nesse capítulo aqui a gente fez a entidade e raiz de agregação do gênero. A gente estava trabalhando aqui dentro, ok? Nosso gênero é o nosso segundo carinha aí, dos quatro que a gente vai trabalhar. A gente já trabalhou com Category, Gênero, depois Cache Member e Vídeo para fechar, ok?

**[00:49]** Então, no próximo capítulo aí a gente vai acabar pegando aqui os use cases, mas nesse capítulo aí a gente focou no domínio, né? E ali, conversando com os especialistas do domínio, o que nos foi passado, hipoteticamente, foi... Teria nome, tem nome, a gente colocou o nome ali. Também poderia habilitar e desabilitar, a gente criou ali o Activate e o Deactivate, criou ali a propriedade para trabalhar o habilitar e desabilitar. Também, sabe da data de criação? A gente criou ali a propriedade para dar respaldo a essa demanda aí, né? A esse item, esse copo. A gente também vai ter o vinco com Categories, que foi o último que a gente trabalhou aí, que a gente conversou sobre a questão do relacionamento entre agregações, né? Que a gente optou por seguir a linha que o Valverde não traz no livro da capa vermelha ali, né? Que é utilizar o ID como essa ponte aí, utilizar o ID como relacionamento, né?

**[01:40]** Ali no livro também ele traz a ideia de utilizar um Value Object para encapsular esse ID dentro de um Value Object também. Pode ser uma linha legal. Aqui a gente fez um pouco mais simples, né? A gente fez direto o ID ali, que também dá certo, também fica bem legal. Beleza. Bom, aí as restrições também, a gente tinha só uma restrição nesse capítulo aí, que é o não podemos ter gênero com nome em branco. Foi bem tranquilo, até mais tranquilo do que a gente fez no Category, lá na categoria. E agora, então, tá ok, né? A gente continuou seguindo o TDD, fez ali todos os testes antes de fazer a implementação, né? Se você ver, né? Se você pensar bem aí de como a gente vem fazendo, o TDD, a galera fala que você perde um tempo usando o TDD e etc. Não, a gente não tá perdendo tempo aqui usando o TDD, né? Tá sendo rápido até, tá dando pra fazer tudo bem legal, tá sendo muito mais fácil testar.

**[02:27]** Faz o teste, já testei tudo que eu preciso testar. Eu acho, na minha opinião, a gente ganha tempo, ganha muito tempo usando o TDD, além de ganhar confiabilidade, além de perder, né? Ter muito menos dor de cabeça com o bug. Enfim, TDD, pra mim, eu sempre, sempre tento usar o máximo possível. Somente quando, poxa, tô numa codebase ali muito, muito complicada de fazer testes ou de se utilizar a TDD, ou, não sei, por algum motivo extremo, aí realmente dá pra dar um bypass no TDD. Mas eu acho que em ambientes normais, assim, no fluxo normal de demanda, cara, é muito, muito importante e traz muitos, muitos benefícios pra você utilizar o TDD. E, bom, de maneira geral, foi isso. A gente fez aí o nosso genre, né? Nossa segunda entidade aí, né?

**[03:12]** Raiz de agregação aí, nosso segundo item do nosso domínio. E, bom, muito obrigado por estar comigo mais uma aula. Espero que você tenha gostado desse capítulo, gostado dessa aula. E até a próxima. Abração, hein? Valeu!

---

← [Implementando o RemoveAllCategories](../m07-dominio-genre/f336-m07-a08-implementando-o-removeallcategories.md) · [Apresentação do capítulo](../m08-use-cases-genre/f336-m08-a01-apresentacao-do-capitulo.md) →
