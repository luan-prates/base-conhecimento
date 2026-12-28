---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Entidade e repositório de Categoria"
aula: 1
titulo: "Criando a pasta shared do core"
duracao: "07:40"
status: transcrita
conteudo_id: 13771
video_id: "daccd96a-8648-4572-986d-c5b64aa5e38b"
temas: []
---

# Criando a pasta shared do core

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Entidade e repositório de Categoria](f345-m04-entidade-e-repositorio-de-categoria.md)

← [Código-Fonte](../m03-codigo-fonte/f345-m03-a01-codigo-fonte.md) · [Criando entidade Categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a02-criando-entidade-categoria.md) →

## Transcrição

**[00:00]** Salve, beleza? Continua a nossa saga aqui, a nossa API do catálogo. Eu quero mostrar exatamente o que eu copiei do microserviço anterior ali na pasta shared, porque obviamente nós vamos aproveitar muitas coisas ali. Tem aquelas definições de entidade, de aggregate root, value objects e mais um monte de outras coisas. Então, nós não vamos desenvolver isso do zero. Eu já trouxe aqui para dentro da aplicação, mas eu quero justamente mostrar o que eu trouxe e isso, claro, vai ficar aí no commit, ficando fácil para que vocês identifiquem ali as mudanças que foram feitas. Eu quero que vocês entendam exatamente o que vai sendo feito aqui no decorrer do projeto. exatamente o que vai sendo feito aqui no decorrer do projeto. Então, bora lá. Inclusive, eu tenho aqui um commit com 38 arquivos.

**[00:53]** Não significa que eu vou fazer com 38. Vai ser com menos, vai ser fragmentado. Então, eu acabei copiando a pasta shared. O application do shared eu não copiei ainda. Depois a gente vai fazer essa cópia, não tem caso de uso, eu quero só copiar o que é necessário. Então tem toda a parte ali de domínio, apesar que o repositório poderia copiar depois, mas já acabei copiando também. Inclusive vai ter novidade aqui no repository interface, o contrato de repositório, mas a gente vai abordar isso depois. Então tem a pastinha de erros ali com os erros, not found padrão, invalid UID, argumento inválido, a questão de validação é a mesma coisa, já o class validator com a parte de notification, value object e o aggregate routine, que está vindo aqui com a parte de domínio, ou melhor, parte de eventos. Eu vou fazer o seguinte, pessoal, eu só quero colocar exatamente o que é necessário.

**[01:56]** Eu até poderia deixar como implementação pronta essa questão de eventos, a gente não vai ter eventos aqui, então eu quero somente utilizar o que é necessário então eu vou retirar toda essa parte aqui se no módulo extra alguma coisa assim a gente precisar ok, inclusive por enquanto, então eu vou até tirar o event emitter 2, que eu tinha instalado ele, eu vou deixar ele sem. E algo essencial, a gente fazer o tsc no emit, porque essas mudanças aqui provavelmente pode ter algum arquivo que não está importado, não está ok, ele apontou questões lá do test-indicator, não estou interessado nisso.

**[02:46]** E tem alguma coisa aqui de categoria. E a gente vai ver depois o conceito de exclusão lógica, mas isso é futuro. Isso não vai ser abordado nessa aula. Então, nós temos essa pastinha shared aqui já pronta. A parte de infra só tem a parte do testing, que tem ali os helpers de expect do Jest. Inclusive, eu copiei da aplicação sem os comentários, deixando um pouco mais limpo. Então, tem o método ali para poder ver se tem aqueles erros de validação, para ver se um objeto de valor é igual ao outro, e aquele fail que é muito, a gente utilizou bastante no microserviço anterior, para quando tem um tratamento de erro que a gente precisa pegar a exceção, se caso não lançar o erro, a gente joga o fail ali antes do catch, para forçar ele a lançar um erro e mostrar um erro no teste. Então, eu acabei fazendo também no Jest Config aquela configuração ali do setup files after env, então ele já puxa esses arquivos e já deixa isso disponível. Além disso, nós temos também bibliotecas instaladas. O chance, eu já deixei ele aqui porque ele é utilizado estritamente nos fake builders que nós criamos, o test data builder.

**[04:13]** Ele já está instalado aqui, mas o UID é necessário que nós temos um objeto de valor que cria os nossos UIDs. E a gente vai continuar trabalhando com esse conceito aqui. Aí tem a tipagem ali do Chance, beleza. Na verdade, depois também eu posso até instalar ele na hora que vai ser usada a categoria, mas o importante é que a gente rode aqui os testes e que esteja tudo ok. Então, nós temos os testes passando, tem teste categoria que eu não vou abordar nessa aula, mas é exatamente isso aqui que a gente tem no momento. Então, um evento, não vejo necessidade, mas pode ser agregado depois. E aqui, a gente pode começar a pensar nessa duplicação de código, quanto num cenário real, ela pode ser complicada, catastrófica para a evolução dos projetos, porque sempre a gente vai ter essa parte de suporte com o Shared, que o Shared está dando suporte para o nosso projeto está dando suporte para o outro projeto também, os códigos são idênticos, como que a gente faria para poder continuar mantendo isso e não ter que ficar fazendo a duplicação dessas partes, um projeto que usaria bastante esse shared não seria legal copiar, porque uma vez que eu faço a modificação aqui, as outras aplicações estão perdendo essas modificações também então, a gente tem aquele conceito lá do domain design que fala sobre o mapeamento de contextos, como que os contextos, onde que está a barreira do meu contexto e como que ele vai se comunicar com outros contextos,

**[05:55]** com contextos externos. E aí, uma forma da gente organizar isso é o kernel compartilhado. Então, o kernel compartilhado vai de encontro com a gente criar uma lib. E aí a gente poderia deixar uma dica aqui. No caso que o Nest é um framework muito bacana também para poder criar bibliotecas, ele tem aqui a parte de library. A gente pode criar bibliotecas. Não precisa necessariamente ser uma biblioteca que vai se integrar com o Nest, mas se você fizer um Nest Generate Library, minha lib, você já vai criando as bibliotecas, ele já te dá uma estrutura de pastas para você poder criar essa biblioteca.

**[06:44]** Não é necessário você trabalhar ali com módulo, com serviço. Você pode criar uma lib mais avulsa, mas o ponto é que talvez você possa até criar um monorepo aí para poder ter isso tudo num lugar só, ou você cria isso de forma separada também. Você pode criar um projeto apenas como a libraria, uma biblioteca do Nest separado, enfim criar aí um NPM privado para poder fazer essas instalações, seria o mundo mais adequado para esse cenário seria assim, duplicar as fontes seria muito ruim, show de bola pessoal então nós temos esse shared copiado aqui na próxima aula nós vamos criar aqui a categoria a gente vai abordar aqui o agregado de categoria vamos seguindo a nossa saga, é isso aí, e até a próxima

---

← [Código-Fonte](../m03-codigo-fonte/f345-m03-a01-codigo-fonte.md) · [Criando entidade Categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a02-criando-entidade-categoria.md) →
