---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Tools"
aula: 2
titulo: "Como Criar Uma Boa Tool"
duracao: "10:09"
status: transcrita
conteudo_id: 18099
video_id: "b4e4eb75-89a1-4dff-9eb4-6106cdaf02ad"
temas: []
---

# Como Criar Uma Boa Tool

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Tools](fc10-m03-tools.md)

← [O Que É Uma Tool](../m03-tools/fc10-m03-a01-o-que-e-uma-tool.md) · [Fluxo de Invocação da Tool](../m03-tools/fc10-m03-a03-fluxo-de-invocacao-da-tool.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos aprofundar um pouco mais no conceito de TO. Nós entendemos que essa função que é declarada no agente, o agente que está executando ela, obviamente, mas a definição da função é crucial para a execução dela. Veja que nas instruções do agente no System Prompt, não foi falado em nenhum momento... que é para invocar essa tool quando é para listar as faturas. Inclusive, não temos nem a palavra listar, apenas na própria tool. Eu poderia passar uma instrução do tipo, para listar as faturas, use a tool Listar faturas. Sim, em alguns momentos nós tendemos a fazer isso para dar um direcionamento para o agente.

**[01:00]** Mas aqui nós devemos tomar o cuidado, porque... Nesse caso, como nós temos um agente mais simples, isso não é necessário. Isso que eu estou falando serve também para as outras tecnologias de criação de agentes. O próprio nome da tool já é sugestivo. Então está aqui listar faturas. Quando esse agente é executado, ele vai mandar tanto o System Prompt quanto o nome dessas tools lá para a LLM. Então consolidando tudo. E uma vez que eu pedir para listar as faturas, ela vai ver que tem uma tool, ela vai pensar. Ela é um modelo que vai raciocinar com todo o contexto que ela tem. Então, ela vai ver que tem uma tool de listar faturas.

**[01:51]** Opa, então eu vou acabar executando ela. Portanto, é crucial que o seu nome seja muito sugestivo. Não crie aqueles nomes simplistas, em que você tenta reduzir, às vezes, o nome do método por qualquer motivo, isso você faz nas suas classes convencionais fora do ambiente dos agentes. Quanto mais sugestivo for o nome, melhor vai ser, porque aí vai permitir que o modelo faça a inferência. Quando você tem que fazer um system prompt, tem que ficar quase como explicando... Cada detalhe para o agente e para a LLM, então, há um alerta. Então, listar faturas é um nome muito bom.

**[02:50]** Outra dica importante, não coloque tool, porque isso já vai ser considerado uma tool e acaba atrapalhando o contexto. E dependendo do que você tivesse, tool pode ser interpretado de outra forma. Então, só coloque o nome da função conforme... tem que ser, e obviamente aqui eu estou utilizando dentro do mesmo arquivo, nós podemos usar todas as boas práticas de programação para organizar isso no arquivo separado, modularizar e etc. Em relação aos parâmetros, nós Podemos declarar n parâmetros ou quantos nós quisermos, Eu poderia receber aqui qualquer outra coisa, e A recomendação é que, para usar os tipos Primitivos da linguagem.

**[03:43]** Ou, na verdade, os tipos, não só os primitivos, os tipos básicos. Exatamente porque nós estamos lidando aqui com o conceito de serialização. Se eu, em vez do cliente ID, Eu passasse aqui uma classe cliente, Não é que ele não vai conseguir trabalhar, mas ele vai acabar pegando esse objeto Porque imagina que essa informação transaciona lá para o LLM, Então ela vai converter esse objeto em texto. E, dependendo do que tiver dentro desse cliente, Aqui pode ter bibliotecas e outras coisas, Isso pode não ser serializado, dar qualquer problema. Então, a Recomendação é usar inteiro, String, se eu tiver que passar uma lista, não tem problema, Posso colocar o tipo list.

**[04:37]** Se tiver que passar um dicionário, também não tem problema, Mas não use objetos mais complexos. Então, não se acanhe de colocar vários parâmetros. Essa é a dinâmica de programação com as tools. Também em relação aos retornos. O que eu fiz de errado aqui? Client ID, string. Em relação aos retornos. Coloquei... Indefinido, variável, às Vezes, é porque a própria ideia demora para tirar. O retorno também é importante.

**[05:27]** Dessa forma que está aqui, não tem nenhum problema retornar. O que acontece é que, internamente, o SDK nunca vai retornar o dado diretamente. Se você coloca aqui qualquer retorno dessa forma, ele sempre vai converter para um dicionário. Então, ele colocaria assim, resultado dicionário do Python, Que é igual a um JSON, muito parecido com um JSON. E mais a lista, exatamente como meu Próprio autocompletado está demonstrando aqui. Isso aqui é ruim? Não necessariamente. Mas é aquela história de deixar muito claro o que é o dado.

**[06:18]** Nós estamos retornando uma lista de faturas. Então, ter um resultado, Vai fazer diferença zero na execução do agente. Mas, Numa situação atípica, isso pode ter a sua influência. Então, a recomendação é que sempre retorne à boa prática, Sempre retorne no Dicionário. Então, só envolver aqui no dicionário e pronto. Porque aí, quando isso for passado lá para o LLM, Está bem claro que eu tenho uma lista de faturas. Nós podemos até executar de novo. Só para desencargo de consciência. Listar minhas faturas.

**[07:09]** Inclusive, esse warning que ele está mostrando aqui sobre o carregamento da tool, Nós podemos desativá-lo também colocando essa instrução aqui. Disable JSON Schema para função. Então, agora... No próximo, ele não vai mostrar mais. Vamos colocar aqui o cliente, 1, 2, 3, e pronto, agora nós temos o mesmo resultado. E até veja que o formato em relação ao que nós vimos na última aula ficou um pouquinho diferente, ficou até mais estruturado. Enfim, não tem problema que no seu dicionário você tenha n key values.

**[08:00]** Mas desde que tenha aqui chaves. Então, com nomes também sugestivos. Não coloque aqui também result, bori ou qualquer coisa genérica. Tudo é contexto. Mas tem também uma outra informação crucial para tu, que é a documentação dela. Lembra que nós falamos aqui das três aspas que nós podemos definir uma string multilinha? No Python, uma das formas de gerarmos uma documentação para uma função também é usando essas três aspas, que é chamado de docstring. Então, na primeira linha, coloque a documentação e quanto melhor a documentação, mais contexto. Nós podemos falar um pouco sobre a função, aí se...

**[09:03]** Se quisermos, podemos colocar aqui sobre os argumentos e sobre o retorno. Isso é importante porque quando o agente vai invocar essa tool, além do nome da função, dos parâmetros que vão estar tipados, a documentação da tool também é importante. Isso vai dar ainda mais contexto para a LLM, para ela entender. Qual tool ela vai chamar. Ela pode, na verdade, talvez entender que ela vai chamar várias tools em batch. Ela devolve essa informação para a gente. Nós vamos entender isso depois. Então, essa tool que está aqui é a tool recomendada. Veja que, a princípio, eu poderia definir uma tool muito simples e isso poderia ser ruim.

**[09:59]** Então, esses conhecimentos aqui são os conhecimentos cruciais. Para que você consiga criar um bom agente utilizando as tools.

---

← [O Que É Uma Tool](../m03-tools/fc10-m03-a01-o-que-e-uma-tool.md) · [Fluxo de Invocação da Tool](../m03-tools/fc10-m03-a03-fluxo-de-invocacao-da-tool.md) →
