---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 10
titulo: "Criando caso de uso de exclusão de gênero"
duracao: "05:21"
status: transcrita
conteudo_id: 11903
video_id: "e80aa65e-e8ad-4402-bc34-60691837553e"
temas: []
---

# Criando caso de uso de exclusão de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Criando caso de uso de listagem de gêneros](../m17-genre-casos-de-uso/f344-m17-a09-criando-caso-de-uso-de-listagem-de-generos.md) · [Sobre a integração de genre com Nest](../m18-genre-api/f344-m18-a01-sobre-a-integracao-de-genre-com-nest.md) →

## Transcrição

**[00:00]** Salve das belezas! Continuamos aqui com o nosso Code Free Fast Streaming do catálogo. O último caso de uso que nós vamos ver aqui, que é o de exclusão de gênero. É igual de categoria, é o caso de uso que não tem diferença nenhuma, mas vamos só consolidar aqui os testes e também... Então, do Unit of Work, que é, no caso, a exclusão, inclusive aqui até está com maiúscula. E eu posso colocar o nome menor, que é melhor. Nós temos que fazer a exclusão com o Unit of Work, isso é muito importante, porque senão a gente não consegue garantir consistência que ele vai excluir o gênero e os relacionados.

**[00:45]** Então, aqui não vai retornar nada, porque o Delete não retorna nada, então o Output do caso de uso é um Void. Então, vamos dar uma olhada aqui no teste de unidade. Então, eu tenho aqui, no caso, o Unit of Work, que é o que eu tenho. Então, eu tenho que fazer o import dele. Aí aqui, nesse repositório não, mas no caso de uso sim. Então, tem aquele velho teste lá, se ele faz o Not Found quando a entidade não existe e faz ali a exclusão. E aqui também até não coloquei, mas seria interessante fazer aqui um Spy on Do.

**[01:41]** Porque aí depois de fazer o Execute, eu quero ver se ele foi chamado uma vez. Vou acrescentar isso aqui. Então, esses detalhezinhos que às vezes eu não coloquei no teste, a gente tem que se tocar, porque ele é importante. No teste de unidade é que a gente faz essa análise primordial da estrutura. Verificando cada detalhezinho no teste de integração, a gente não está preocupado com isso mais. Então, beleza. Agora aqui no teste de integração, aí vai ter o caso dos Models. A mesma história. Importa o repositório, importa o repositório.

**[02:28]** Importa os Models. Aí aqui, eu fiz até um teste do Rollback, porque... Apesar da gente já ter testado a Yarns of Work lá dentro do repositório, esse teste de Rollback aqui é importante para poder verificar se tem alguma coisa... Porque sempre o teste tem que descobrir bugs no software. Então, criando um gênero, olha o que eu estou fazendo. Estou pegando um evento de quando o gênero é destruído.

**[03:16]** E eu estou adicionando aqui um Listener. Então, ele vai acabar, no momento que ele fizer a destruição, ele vai acabar lançando um erro qualquer, porque eu coloquei esse Reject aqui. Então, eu posso retornar uma promessa e ele vai acabar estourando aqui ainda. Ele vai acabar estourando aqui, que vai causar o Rollback. Então, eu consulto... Melhor, faço o Expect, verificando se tem um gênero que erro, só para poder garantir, removo o Hook e depois olho se o meu gênero está lá. Então, aqui tem um detalhe que o After Destroy, que seria... Na verdade, só o Destroy, tem o Destroy, ele não é disparado.

**[04:04]** Eu acredito que seja porque a gente está usando o Model Destroy, e não a instância do objeto fazendo o Destroy que tem como fazer. Vamos pegar aqui... O que a gente está fazendo aqui. Então, Object.Destroy, ele vai lançar quando a gente fizer assim. Quando a gente fizer assim, com Object.Destroy, acho que ele pega tudo. Se eu lançar qualquer tipo de destruição, ele acaba caindo aqui. Mas tem outras formas. A questão é forçar o erro de alguma maneira. Mas tem que remover o Hook, porque senão depois fica preso no...

**[04:49]** Esse Hook fica aí no Model, se tiver outro teste e ele tiver exclusão, acaba incidindo nesse erro aqui. Pronto, pessoal. Temos aqui os nossos testes rodando. Deixa eu até parar tudo aqui. Vamos rodar todos os testes. Temos que ter tudo na nossa aplicação passando isso aí. Passando tudo, eu vou acrescentar um novo commit para a parte de gênero, e agora a gente vai lá para API e o módulo de gênero no Nest. Então, é isso aí, e até a próxima.

---

← [Criando caso de uso de listagem de gêneros](../m17-genre-casos-de-uso/f344-m17-a09-criando-caso-de-uso-de-listagem-de-generos.md) · [Sobre a integração de genre com Nest](../m18-genre-api/f344-m18-a01-sobre-a-integracao-de-genre-com-nest.md) →
