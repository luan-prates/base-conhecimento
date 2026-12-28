---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cast Member - Entidade"
aula: 8
titulo: "Módulo Nest de CastMember e API"
duracao: "07:10"
status: transcrita
conteudo_id: 11864
video_id: "3b70d34d-b798-49b3-ab05-3511a3a044c1"
temas: []
---

# Módulo Nest de CastMember e API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cast Member - Entidade](f344-m14-cast-member-entidade.md)

← [Either monad](../m14-cast-member-entidade/f344-m14-a07-either-monad.md) · [Sobre o que veremos em Genre](../m15-genre-entidade/f344-m15-a01-sobre-o-que-veremos-em-genre.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando essa saga aqui no nosso CodeFlix, vocês vêm do catálogo, para a gente poder finalizar a parte aqui do Cast Member. Vamos dar uma olhada na API de Cast Member e também ali no módulo do Nest, que a gente acabou criando. A maioria das coisas são basicamente idênticas de categoria, mas tem algumas coisas que a gente tem que prestar atenção, algumas filadas podem acontecer. Então, bora lá para o nosso código. Eu vou começar aqui pelo Controller. Nós vamos ter os cinco casos de uso importados aqui. Não tem diferença em relação aos métodos. Uma diferença que vai ter agora no search é que no use case de listagem, aqui pode lançar um erro.

**[00:51]** Então, eu acabei criando também uma captura Cadê os nossos filtros aqui? Ou eu não criei aqui ainda? Eu acabei que acho que eu não criei aqui, mas é o mesmo princípio aqui do Anti-Validation Error também. É bom que eu lembrei desse detalhe. Eu vou capturar aquele search Validation Error e fazer o tratamento de erro. A gente já aprendeu isso aqui no curso também. Então, esse detalhe é importante. De resto, não temos nenhuma diferença. Em relação ao Provider aqui dos serviços, também nenhuma diferença.

**[01:37]** O registro é idêntico ao de categoria. Já no caso do Presenter, a gente vai receber aqui o enum lá. Ele vai sair como output dos casos de uso. A gente só pega o valor também, não tem nenhuma diferença. Em questão do módulo de Cast Member, também nenhuma diferença. Mas a pegadinha que a gente tem em relação ao Cast Member está aqui nesse parâmetro que eu acrescentei. No Validation Pipe, o transform igual a true. Ele vai forçar o Casting dos dados, ou dos tipos.

**[02:28]** E aqui a gente tem que tomar um cuidado, por quê? Vamos imaginar que na hora que a gente está fazendo um Cast Member para poder fazer uma busca, eu vou lá e faço isso aqui. Aqui no Type eu passo 1, acho que é o diretor. Na hora que chegar aqui o nosso DTO, que está herdando do input, mesmo que a gente colocou esse enum aqui, que acaba sendo um inteiro, ele vai jogar um string aqui. Ele não vai fazer a conversão.

**[03:15]** Então, quando a gente coloca esse transform igual a true, se você tiver, por exemplo, um number aqui, aí ele vai forçar esse Casting. E isso faz total diferença, porque se a gente pega o valor como string e acaba passando lá para o Cast Member Repository, esse string vai dar zika aqui na nossa validação. Vai chegar aqui e falar, mas por que eu não estou conseguindo passar? E às vezes poderia até ter um bug aqui que você acabaria passando lá para o banco de dados, e o banco de dados não consegue consultar. Então, esses detalhezinhos do Casting já seria bom ser resolvidos na questão de validação de sintaxe.

**[04:01]** A nossa camada de domínio não deveria se preocupar com isso. Deveria ser passado para ela as informações já minimamente validadas em questão de sintaxe. Então, isso aqui é muito importante. Acaba que, como a gente tem esse filtro, que ele vai acabar sendo assim... Vamos fazer aqui uma simulação. Vou ter Cast Members com o filter na posição name, vai ser igual a xpto, e filter na posição type vai ser igual a 1, para ele poder ficar ali sobre a key filter, o que a gente recebe dessa forma. Você tem que tomar o devido cuidado no seu teste end-to-end.

**[04:50]** Vamos pegar o teste end-to-end, que é a diferença aqui. Vamos... Aqui na listagem. Então, tem lá as features, mas na hora de fazer a chamada, eu estou fazendo um carry params, mas não utilizando o rlsearchparams, que ele não vai conseguir, por padrão, trabalhar com a serialização, criando a carry string bonitinha, quando eu tenho parâmetros complexos. Então, eu estou utilizando o carry string, que é uma lib, que é muito utilizada com o Node. Inclusive, a gente até poderia adicionar ela em Dependence, mas tem alguém aqui em Dependence que acaba instalando ela, então, acabei não adicionando.

**[05:43]** Mas esse aqui é um outro detalhe, que você pode ficar ali um tempão até descobrir. Um tempão até descobrir. É muito chato ficar fazendo a carry string na mão, então, passando aqui para essa lib, acaba sendo mais produtivo. Mas, de forma geral, também os testes end-to-end, os testes de unidade do controller, é a mesma história com a sua devida especificidade ali, porque tem o type, tudo aí está no commit, para vocês poderem olhar, pessoal. Então, esse aqui é o Cast Member, o que eu aconselho vocês em relação a fase de projeto. Não olhe o código fonte que eu fiz, inclusive com o ídere e tudo mais. Implemente da forma que está ali, depois você faz a refatoração de novo, e isso é muito importante, principalmente se você não tem experiência com testes, porque essa sequência de mudanças, e você fazendo refatorações no código, e rodando o Jest, vai causar um monte de problemas, forçando você a ficar quebrando a cabeça ali para poder resolver as questões, e você vai ganhando experiência com testes e também com refatoração de código.

**[06:57]** E a gente precisa criar essas competências. Maravilha! Então, com o Cast Member criado agora, bora para a nossa entidade de gênero. Então, é isso aí, e até a próxima.

---

← [Either monad](../m14-cast-member-entidade/f344-m14-a07-either-monad.md) · [Sobre o que veremos em Genre](../m15-genre-entidade/f344-m15-a01-sobre-o-que-veremos-em-genre.md) →
