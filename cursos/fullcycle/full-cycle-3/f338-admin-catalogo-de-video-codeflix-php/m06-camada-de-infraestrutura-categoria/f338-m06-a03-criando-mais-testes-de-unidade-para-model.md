---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 3
titulo: "Criando mais testes de unidade para model"
duracao: "08:10"
status: transcrita
conteudo_id: 7729
video_id: "5b6cb53f-2a28-4df0-b627-8e620e7f377a"
temas: []
---

# Criando mais testes de unidade para model

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Criar teste de unidade model categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a02-criar-teste-de-unidade-model-categoria.md) · [Criando estratégia para testes de unidade models](../m06-camada-de-infraestrutura-categoria/f338-m06-a04-criando-estrategia-para-testes-de-unidade-models.md) →

## Transcrição

**[00:00]** Continuando os testes aqui, o próximo teste que a gente tem que fazer, eu vou verificar se os models, se o meu model2 específico, depois a gente vai aproveitar isso, ele tem esse atributo, chamado incrementing, com valor de false, é bem importante isso, já que a gente está trabalhando com o tipo UUID, ok, então, vamos criar isso, no nosso categorizante de teste, vamos criar aqui o nosso novo teste, public function, teste, eu vou chamar esse teste aqui que, por exemplo, incrementing is false, então, como hoje é um atributo público, fica bem fácil de fazer, basta simplesmente a gente pegar o nosso model, e aqui no nosso model, a gente tem o nosso incrementing, ok, então agora basta simplesmente verificar se o valor é uma falsa, basta acertar false, e passa o valor, ctrl alt r para rodar o teste, rodou, passou, já era, depois eu dou para fechar aqui, e bora para o próximo teste.

**[01:29]** Vamos verificar esse testes aqui também, verificar se tem esses valores aqui, ou seja, eu vou falar que todos os nossos models precisam ter esses valores aqui, obviamente um model por outro pode variar, então eu vou criar depois um dinâmico que me permita variar isso, mas, de forma geral, eu vou validar que realmente existem esses caras, então, vamos para o nosso teste, teste S, testes, vou falar quais testes precisa ter, testes need, quais que precisa, a gente precisa ali do teste para id, vou deixar na mesma linha, para não enxugar nesses testes, para ficar mais fácil de leitura, e a gente precisa de um para id e outro para executive, a gente poderia ter esse fiscal tipo, por exemplo, aqui do tipo string, você poderia validar exatamente como está, então eu vou fazer isso, vou até jogar aqui para mim de baixo mesmo, até aqui, para garantir o formato, e eu vou fazer falhar, porque eu vou fazer algo bem legal agora também, vamos lá para o nosso teste, teste id, tipo string, executive do tipo boolean, vou colocar aqui o nosso delete, at, que é o que a conta tem lá, ela é do tipo dateTime, então precisa ter esse cache aqui para dateTime, legal, isso é o que precisa, e agora vamos ver os caches que tem, vamos lá para caches, a gente pega o nosso model, e, do lado eu já tenho um método chamado get, veja que ele tem várias opções, getCaches, então a gente tem os retornos atributos,

**[03:13]** retorno da conexão, o nome da conexão, o nome da coluna, veja que tem muitas opções, então veja que tem uma infinidade gigantesca de coisas que você pode validar aqui, então no caso eu quero os caches, ele vai me devolver justamente o cache, você pode ter que rodar isso aqui no dump, simplesmente para ver o que tem de value, isso é o que ele tem, e agora a gente faz um setEquals, um setEquals, então o que foi esperado, e o que tem é isso, pode dar errado, porque, obviamente, ctrl-R, opa, passou, não deveria, por que, o que foi esperado, vou dar um dump nesse cachê para ver, ctrl-J, ctrl-alt-R, olha, nosso dump, tudo certo, setEquals, não era para dar errado, se não tivesse passado aqui, aí sim ia dar erro, na realidade, querendo fazer o erro,

**[05:03]** acabei fazendo certo, ironicamente, depois de full, o Largo já inclui o DateTime no cache, perfeito, certinho, inclusive, para deixar bem visível isso, a gente poderia passar aqui também, não tem problema, ele faz automático, mas a gente pode deixar aqui, para ficar bem coerente, e, o que mais a gente pode testar aqui, pode testar também os relacionamentos e tudo mais, por enquanto, eu não vou testar os relacionamentos aqui, pelo menos não de categoria, mas depois a gente pode testar nos outros, é importante isso, por que eu não vou testá-lo agora, por que, a gente ainda não tem as outras tabelas, então não tem o que relacionar aqui, mas depois teremos nossos relacionamentos com outros modos, outras tabelas, e a gente vai validar isso também, é um ponto importantíssimo, porque a gente garante que todos os nossos classes aqui, ou seja, todos os nossos models, também terão os relacionamentos que precisam, é um ponto bem importante, basicamente é isso, então a gente testou se tem implementado os nossos Traits, se declarou aqui o Fillable, ok, não o Fillable não declarou, deixa eu ver, não testei o Fillable não, olha, já passou batido o Fillable, então vamos testar aqui o Fillable, vou fazer aqui, na, depois das Traits, peguei na sequência certinha, depois testo os Traits, e agora eu testo os Fillables, ok, então

**[06:54]** primeira coisa, vamos pegar os Fillables que eu preciso, então o que eu preciso, esperado, vou copiar aqui, isso daqui é o esperado, e o que temos é um Model, vamos usar um Get, desde que ele te mostre as opções, temos o nosso Fillable, perfeito, e agora a gente faz o nosso SetPickles, vamos pegar aqui o esperado, isso, e o que nós temos é isso, Ctrl Alt R, deixo rodar, passou certinho, importante que também, acho que eu nem falei, quando você roda um teste dessa forma, que veja que ele está filtrando tanto a Class, ou seja, está passando diretamente essa Class aqui, e filtrando pelo nome do método, então nossos testes aqui estão perfeitos.

---

← [Criar teste de unidade model categoria](../m06-camada-de-infraestrutura-categoria/f338-m06-a02-criar-teste-de-unidade-model-categoria.md) · [Criando estratégia para testes de unidade models](../m06-camada-de-infraestrutura-categoria/f338-m06-a04-criando-estrategia-para-testes-de-unidade-models.md) →
