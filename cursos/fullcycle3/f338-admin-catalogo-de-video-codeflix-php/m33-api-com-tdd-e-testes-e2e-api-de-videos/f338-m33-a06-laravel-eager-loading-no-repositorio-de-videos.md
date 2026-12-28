---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 6
titulo: "Laravel eager loading no repositório de vídeos"
duracao: "04:41"
status: transcrita
conteudo_id: 9064
video_id: "b81e53b0-f93b-4995-b60d-6fb6a52e0878"
temas: []
---

# Laravel eager loading no repositório de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Testes e2e e implementar paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a05-testes-e2e-e-implementar-paginacao.md) · [Validar estrutura do json de retorno de paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a07-validar-estrutura-do-json-de-retorno-de-paginacao.md) →

## Transcrição

**[00:00]** Na última aula a gente fez o nosso dump aqui, simplesmente pra saber o que estava retornando pra gente. Porém, a gente pegou um erro agora, não um erro, mas um ponto de desatenção, eu não sei qual é a crítica que ficaria pra esse caso, mas enfim, faltou retornar justamente as mídias do vídeo, faltou retornar também a thumb, banner, a thumb half e coisas do tipo. Então, o que a gente vai fazer agora? Entender a nossa dinâmica. Quem não está retornando isso é o user case, então é a responsabilidade dele retornar isso. Quem der a retornar é o nosso repositório, ele passa por um presenter, então a forma como a gente implementa o repositório está perfeita, é assim que tem que ser e é assim que a gente continua. E como que resolve isso? Antes de resolver, eu quero mostrar aqui o que está acontecendo.

**[00:47]** Eu não tenho o Xdebug instalado aqui, poderia facilitar esse teste que eu vou fazer agora, mas tem paz. Quando a gente fabrica o nosso repositório de vídeo, que é o que no final das contas pega os dados das tabelas, manda para o nosso presenter, que retorna justamente para o user case. Quando a gente fabrica o nosso vídeo eloquente de repositório, temos aqui o nosso paginete com o que a gente está trabalhando, está tudo bonitinho, com os filtros, a ordenação, etc. Está tudo ok, exatamente como tem que ser. O grande ponto, o erro não está no presenter, o presenter está perfeito, não precisa mudar nada, não precisa mover o presenter para esse caso aqui, ele vai atender muito bem. Qual que é o ponto? Veja que eu estou simplesmente retornando os dados da nossa tabela de vídeo, mas a gente tem a tabela de mídia relacionada, a gente tem a tabela com as informações das imagens, ou seja, tem voltando informações de outras duas tabelas e a gente tem os relacionamentos no módulo.

**[01:40]** Saber que o nosso módulo de vídeo, ou seja, nós temos o relacionamento de mídia que retorna as mídias do vídeo, que no caso é, as mídias aqui, nós temos duas mídias na verdade, a mídia do vídeo, que é o vídeo do vídeo, o trailer, o banner, ou seja, vão estar voltando algumas informações bem importantes e bem relevantes aqui para a gente. Como a gente retorna isso? Bem simples, lá no nosso presenter, só onde eu mostro aqui, se abrir com o nosso presenter, ele está bonitinho, a gente pega os itens, são os itens que ele retornou para mim e simplesmente converte isso para STD Class, a gente tem esse ResolveItems, que faz um forage indecisivo e converte para STD Class, para a gente trabalhar com os nossos dados de forma mais limpa possível, assim, dessa forma, fazendo assim, a gente respeita justamente a arquitetura limpa, onde eu não mando dados do larval para o nosso use case, não faz sentido.

**[02:31]** Quando eu devolvo algo da nossa camada de infra para o nosso use case, eu converto isso para um STD Class, devolvo para lá e eu estou em paz em relação a isso, beleza. Então, o que faltou aqui no nosso repositório? Faltou eu retornar também aqueles relacionamentos, e o Larval já fez isso de forma muito de graça, ou seja, basta simplesmente passar um if aqui, você pode fazer um dd, e eu vou devolver todos esses relacionamentos que eu preciso aqui, que no caso é o media, o trailer, vamos passar aqui um array com essas informações, retorno a media, retorno o trailer, vou retornar também o banner, retornei o banner, a Thumb e ThumbHalf, vamos retornar todos esses relacionamentos.

**[03:21]** E agora retorna o nosso ThumbHalf também, e fechou. E se você debugar aqui agora, o que o nosso presente retorna, posso debugar isso no próprio Controller, vamos abrir ele aqui de novo, e no Controller, se eu debugar esse itens, só para a gente ver o que está chegando aqui, vou dar um Ctrl Alt R para rodar esse teste aqui, veja que agora está retornando as informações certinhas, então quando não tem nada na media, retorna NULL, quando não tem algo no trailer, retorna NULL, quando não tem algo no Thumb, retorna NULL, ThumbHalf, e assim por diante, então a gente resolve simplesmente, fazendo aqui o if, para trabalhar com o reload, ele já retorna os dados para a gente exatamente como precisa, então faltou isso daqui na nossa camada de infra, ou seja, lá no repositório, fazendo isso, ele já devolva as informações para a gente que precisa, diretamente no nosso, ou seja, diretamente no nosso, diretamente da camada de infra para o nosso Use Case, depois passa isso para o GTO, e está tudo em paz, eu não preciso fazer, ou seja, cronóloga de não-credit ou nada do tipo, esse case já está muito ok para a gente, exatamente como nós precisamos.

---

← [Testes e2e e implementar paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a05-testes-e2e-e-implementar-paginacao.md) · [Validar estrutura do json de retorno de paginação](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a07-validar-estrutura-do-json-de-retorno-de-paginacao.md) →
