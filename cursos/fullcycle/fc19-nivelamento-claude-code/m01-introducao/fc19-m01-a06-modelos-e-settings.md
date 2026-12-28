---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Introdução"
aula: 6
titulo: "Modelos e settings"
duracao: "11:14"
status: transcrita
conteudo_id: 18391
video_id: "d4c90e2d-0254-4441-b6b0-c04f63c8fe2d"
temas: []
---

# Modelos e settings

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Introdução](fc19-m01-introducao.md)

← [Login](../m01-introducao/fc19-m01-a05-login.md) · [Modos e settings](../m01-introducao/fc19-m01-a07-modos-e-settings.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente fez aí o nosso login, efetivamos um teste para entender se realmente deu certo ou não, vamos falar um pouco sobre os modelos que o Cloud Code tem disponível, tá? E também vamos falar um pouco sobre a parte de settings, que a gente pode trabalhar em cima do Cloud Code, tá? A primeira coisa que eu vou fazer aqui é dar um barra model, e ao executar este comando, a gente vai entender aqui quais são... os modelos atuais que nós podemos utilizar. Lembrando que isso aqui, a gente vai ter uma alteração a partir do momento em que você está vendo esse vídeo, porque os modelos podem, de certa forma, ir atualizando versões e tudo mais, mas, de forma geral, a ideia é mostrar o comando em si. Então, a gente tem aqui, atualmente, quatro tipos de modelos diferentes. Então, nós temos aqui o Opus, o Fable, o Sonnet, E também nós temos o Raikou, tá? Eles próprios já se descrevem, mas vou passar rapidamente em cada um deles para que fique claro o que cada um faz, tá? Então, o Fable, na data atual, ele é o modelo mais potente aí que nós temos, tá? Seguindo do Opus e depois o Sonnet, por fim, o Raikou, tá? O Fable, atualmente, ele está em fase beta, ok?

**[01:22]** Então, por padrão, se eu pudesse elencar ele retirando o Fable, nós teríamos aqui o Opus, o Sonnet e o Raikou. O Opus é recomendado para uso do dia a dia, porém em momentos de tarefas mais complexas, como, por exemplo, processos de planejamento, onde você vai ter que lidar com várias coisas ao mesmo tempo. O Opus é muito interessante para esse tipo de coisa. Além disso, coisas mais complexas, que vão exigir, de fato, do modelo um pensamento um pouco mais estruturado e tudo mais. Depois disso, a gente tem o Sonnet e, por fim, a gente tem o Raikou. O Sonnet é um meio termo para as nossas tarefas diárias.

**[02:09]** Então, geralmente, após o processo de pensamento, de estruturação da nossa ideia, a gente pode utilizar e optar pelo uso do Sonnet para a construção e implementação dessa ideia. Ele tende... a funcionar muito bem. E, por fim, a gente tem aqui o Haiku, que é um modelo um pouco mais abaixo, se comparado nos benchmarks, mas ele é interessante para fazer também algo um pouco mais rápido e que, eventualmente, não demande uma estrutura de pensamento tão lógica assim. Inclusive, é importante que vocês entendam que... De forma geral, quando a gente faz a seleção de um modelo, a tendência é que a gente vá usar esse modelo durante toda a nossa sessão ali até que a gente altere o uso desse modelo.

**[03:00]** Porém, existem algumas tarefas que o próprio Cloud Code lança subagentes e aí, neste momento, o Cloud Code consegue selecionar modelos específicos para executar aquela tarefa. Exemplo. Quando a gente pede um processo de exploração, De listagem de diretório e tudo mais, ele tende a fazer isso utilizando o modelo RAIco, porque ele é muito rápido para isso. Então, a gente consegue ter uma resposta do subagente de forma muito mais rápida. Mas, de forma geral, a nossa ideia aqui é que, ao selecionar o seu modelo, você estará utilizando ele dentro daquela sessão e das próximas até que você altere. Por padrão, hoje, O Cloud Code está utilizando o Opus 4.8, certo?

**[03:49]** Isso pode mudar a partir da data que você está assistindo esse vídeo. E durante as aulas aí, a gente vai continuar utilizando o modelo padrão, ok? Então, já tenho aqui o meu padrão, que é o Opus 4.8, setado. Beleza, pessoal? Bom, além disso, a gente também tem um outro carinha que se chama Effort, que é a eficiência, né? Então, se a gente vir aqui... e dar um effort, você pode perceber que a gente tem algumas opções atualmente. Nós temos low, medium, high, X-high, max, ultra-cold e alto. Basicamente, isso aqui é como o modelo vai se comportar. Ou seja, como a gente consegue controlar a profundidade de raciocínio do nosso modelo.

**[04:40]** E aí nós temos aqui... esse monte de opção, tá? Mas isso é facilmente controlado também no nosso barra model. Se a gente der uma olhada aqui, ó, temos Opus, Sonnet, Fable, com exceção do RAIco, que não tem nada de effort, como vocês podem perceber aqui abaixo, a gente consegue selecionar o modelo e controlar com as setas direcionais qual é o effort que nós queremos, ok? Neste caso, o padrão é trabalhar com high effort, mas se você quiser, você pode alterar sem nenhum tipo de problema, tá? Eu recomendo fortemente que vocês utilizem o padrão recomendado e eu já digo um pouco mais o que é cada um e tudo mais, tá? Então, aqui no próprio seleção de modelo, a gente pode também fazer essa configuração, mas se caso você quer escolher primeiro o modelo... E depois, setar o effort, a gente também tem essa opção, ok? Então, aqui temos high, tem o X-high, temos o alto e assim por diante, beleza?

**[05:50]** Falando deste carinha de effort, o que significa cada etapa dessa? Bom, então, quando a gente está falando ali dos níveis disponíveis, a gente tem o low, medium, high, X-high e o max, né? E depois a gente tem também o ultra-cold. Quando nós falamos do low, Nós estamos falando ali de um controle de raciocínio muito menor, tá? Ele vai tender a responder muito rápido, muito mais direto. E o uso recomendado disso seria para tarefas bem simples, né? Como, por exemplo, criação de butterplates, scripts de CISD e coisas nesse sentido. Quando a gente passa para o Medium, aqui a gente tem algo um pouco mais equilibrado, né? Bom... Para a maioria das tarefas do dia a dia, então, pequenas implementações e coisas nesse sentido, nós temos o default, que é o high. Basicamente, vai ser um raciocínio um pouco mais aprofundado, Utilizado para problemas mais complexos.

**[06:49]** Inclusive, esse, como eu disse a vocês, é o padrão do Sonnet, do Fable e também do Opus. Então, utilize esse. Para momentos em que você realmente precisa de algo um pouco mais aprofundado. E temos também o X High. Esse carinha, Basicamente, vai ser utilizado para implementações de tarefas bem complexas, onde exige, de fato, um pensamento um pouco mais estruturado. E, por fim, nós temos o Max. E aí, aqui eu já não recomendo tanto o uso, porque de fato o consumo de tokens vai ser muito alto. Ele, eu só realmente aconselho o uso para decisões muito críticas, no qual a qualidade, segurança e coisas nesse sentido são o ponto-chave.

**[07:44]** Apesar de que a gente consegue fazer essas decisões também com o RAI. Por isso que, desde o começo, eu havia falado para vocês utilizarem... o recomendado ali, que é o RAI, que vai muito bem. A gente consegue trabalhar de forma diária com ele sem nenhum tipo de problema. E além disso, caso você precise acelerar alguma coisa, você pode optar por trocar o modelo. Então, se você utilizar o Opus, por exemplo, 4.8, utilize-o para operações um pouco mais complexas, tomadas de decisão, estruturação, utilize o Sonnet, por exemplo. Que ele acaba sendo um modelo bem mais rápido, se comparado com o Opus, para a implementação do dia a dia, beleza? Bom, para a gente finalizar essa aula, também quero falar um pouco de um outro comando, que é o comando de config, tá?

**[08:35]** Isso aqui são configurações do próprio Cloud Code. Então, aqui vocês podem perceber que a gente tem várias coisas que a gente pode utilizar. Vou passar por alguns itens. Que particularmente acho que é muito importante vocês conhecerem também, tá? O primeiro deles é a parte do Auto Compact. O que acontece, pessoal? Por padrão, esse cara vai vir sempre ligado, tá? E esse cara vai fazer o seguinte, toda vez que a sua janela de contexto chegar a um determinado valor, se eu não me engano, o padrão dela é 80% ou 95%, tá? Da janela... De contexto total, ele já vai realizar o processo de autocompactação, ok? Depois disso, a gente também tem um outro carinha que se chama o Thinking Mode.

**[09:23]** Esse cara, atualmente, ele também já vem padrão True, ok? E ele serve para que eu consiga controlar se vai ter um processo de reasoning, de raciocínio ligado ou não. Ou seja, se eu vou permitir que o Cloud faça uma passagem ali de raciocínio interno antes de eu responder, de ter de fato aquela resposta, perfeito? Temos também um outro carinha aqui, que é o verbose output. Esse cara, ele pode ajudar em alguns momentos ou não, tá? Mas basicamente, ele vai definir como o output é enviado para a sua UI. Quando ele está falso, a gente tem algo um pouco mais resumido.

**[10:12]** Quando ele está true, caso você queira entender de fato o funcionamento e tudo mais. Você pode habilitá-lo e aí você vai ter todo um RAW descritivo de tudo o que aconteceu, como rodou e tudo mais. Fora isso, a gente tem um outro item aqui que é bem interessante também, que é o nosso default permission mode. Esse cara, ele vai alterar, se a gente for apertando Enter aqui, ele vai ficar alterando a forma que o Cloud vai ser iniciado, tá? Isso a nível global, ou seja, todas as vezes que eu iniciar o Cloud, a partir do que eu selecionei aqui, eu sei que ele vai iniciar por padrão nesta forma, beleza? E é claro que aconselho vocês a darem uma olhada aqui de forma geral nos outros itens, tá? Para que vocês conheçam um pouco mais.

**[11:01]** Das configurações que a gente tem aí, mas tentei resumir ali as mais importantes, porque mais pra frente a gente vai conhecendo aí algumas outras e também falando um pouco dos comandos, beleza? Então, é isso aí.

---

← [Login](../m01-introducao/fc19-m01-a05-login.md) · [Modos e settings](../m01-introducao/fc19-m01-a07-modos-e-settings.md) →
