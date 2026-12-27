---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt Evaluation"
aula: 6
titulo: "Datasets"
duracao: "05:25"
status: transcrita
conteudo_id: 16861
video_id: "93d99c54-c927-4aba-8890-f94ea3389c36"
temas: []
---

# Datasets

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt Evaluation](fc06-m08-prompt-evaluation.md)

← [Evaluators](../m08-prompt-evaluation/fc06-m08-a05-evaluators.md) · [Entendendo estrutura dos exemplos](../m08-prompt-evaluation/fc06-m08-a07-entendendo-estrutura-dos-exemplos.md) →

## Resumo da plataforma

### Dataset como insumo da avaliação
Avaliação de prompt depende de um conjunto de casos estruturados antes de qualquer execução. Sem esse insumo, não existe base comum para medir comportamento, comparar versões nem validar pressupostos com consistência. O ponto que costuma travar equipes não é a ideia de avaliar, mas a preparação dos dados brutos em um formato reutilizável. Por isso, o dataset deixa de ser detalhe operacional e vira parte central do experimento.

### Duas formas de obter um dataset
Um dataset pode nascer de execuções reais de produção ou de geração sintética com IA. No primeiro caminho, a equipe coleta casos reais, normaliza os dados e os transforma em uma estrutura comparável; isso tende a refletir melhor o uso do sistema, mas exige limpeza e organização. No segundo, um prompt bem construído pede à IA múltiplos exemplos cobrindo variações específicas; isso acelera a montagem inicial, especialmente quando ainda não há volume real suficiente. As duas estratégias são válidas, desde que o resultado final seja estruturado e útil para testar hipóteses.

### LangSmith como ferramenta de organização
LangSmith funciona aqui como a ferramenta usada para cadastrar, armazenar e executar os exemplos do dataset. A conta de desenvolvedor permite começar com baixo atrito: criar conta, gerar API key e rodar experimentos pequenos sem necessidade de infraestrutura própria. Em cenários não produtivos e com poucos exemplos, isso é suficiente para preparar a base de testes do capítulo. O detalhe importante não é a ferramenta específica, mas o fato de ela impor uma organização explícita dos casos.

### Estrutura input/output do dataset
Retomando o cenário de revisão de código, cada exemplo do dataset é representado como um JSON com pelo menos `input` e `output`. O `input` descreve a tarefa que a IA deve executar, incluindo linguagem, instrução e o trecho de código a ser analisado. O `output` registra a resposta esperada para aquele caso, servindo como referência para a avaliação posterior. Essa estrutura transforma um teste informal em um caso reproduzível.

### Metadados para segmentar os casos
Além de `input` e `output`, o dataset inclui metadados como tópico e categoria. No exemplo, o tópico identifica o domínio técnico do caso, como `HTTP Client`, enquanto a categoria classifica uma dimensão relevante, como robustez. Esses campos não são ornamentais: eles permitem filtrar, agrupar e interpretar resultados por tipo de problema. Quando uma versão do prompt falha mais em uma categoria específica, os metadados ajudam a localizar a regressão.

### Exemplo concreto com análise de código Go
O caso prático usa código Go como entrada e pede que o sistema analise o trecho e retorne um JSON com `findings` e um `summary` curto. Os `findings` descrevem problemas encontrados, como ausência de timeout, linha afetada, descrição e severidade; o `summary` consolida as principais correções sugeridas. Com cerca de 18 exemplos desse tipo, o dataset já fornece uma base inicial para testar se o prompt identifica problemas de forma consistente. O valor do exemplo não está apenas no código Go, mas no fato de cada caso já nascer com entrada, saída esperada e contexto classificatório.

### Conexão entre dataset e evaluation
O dataset não substitui o prompt; ele prepara o terreno para medir o efeito do prompt sobre os mesmos casos. Retomando a referência já estabelecida de ground truth, o `output` esperado de cada exemplo passa a ser a base contra a qual a saída gerada será comparada. A partir daí, o processo de evaluation deixa de ser improvisado e passa a operar sobre entradas repetíveis. Em outras palavras, o prompt só pode ser avaliado de forma técnica quando existe um conjunto de exemplos pronto para alimentá-lo.

## Transcrição

**[00:01]** Bom, pessoal, agora que eu dei uma visão bem geral, dá pra perceber que tem bastante coisa que a gente vai ter que cobrir, é importante agora a gente colocar o pé na areia e a gente começar a brincar com tudo isso. Então, somente pra você saber, eu criei um dataset. Esse dataset, o que é no final das contas? É um conjunto de dados estruturados, que eu vou criar em uma ferramenta. Ou seja, eu vou utilizar a Langsmith para dar esses exemplos, tá, galera? Mas existem diversas ferramentas que fazem isso e existe a forma manual também de você fazer isso, tá? Mas, obviamente, eu vou utilizar a Langsmith para fazer isso, estou utilizando a conta de desenvolvedor, ou seja, basicamente é entrar, criar uma conta gratuita, pelo menos no momento dessa gravação, criar uma API key e fazer suas execuções. Se você passar muitas execuções, ele vai te dar um rate limit no final das contas ou vai querer te cobrar, mas como ali não são muitos exemplos ou a gente não está fazendo nada em produção, é super ok a gente trabalhar ali com o langsmith, tá? Mas isso aí, no momento, é detalhe. O importante a gente entender é que, para a gente avaliar algo, eu tenho que ter o dado antes para eu avaliar.

**[01:22]** E esses dados têm que estar estruturados. Então, uma das coisas que eu percebo, e que acabam sendo mais chatas no meio desse processo, é realmente você conseguir ter um dataset expressivo que consiga testar e validar os seus pressupostos no meio de todo esse processo. Como que você, no final das contas, consegue ter um bom dataset? Você tem dois pontos que você pode fazer como dataset. Um ponto é realmente pegar as execuções reais que você teve em produção, pegar esses dados simplesmente e normalizar esses dados e tornar ele numa estrutura que a gente vai utilizar, por exemplo. Uma outra forma de você também conseguir fazer o seu dataset é usar, inclusive, IA para fazer isso. Então, você pode criar um Bond Prompt e pedir para IA gerar um dataset com não sei quantas opções diferentes, cobrindo determinados detalhes, e ali você vai ter o seu dataset que você vai poder trabalhar.

**[02:27]** Beleza? Mas, de forma geral, o dataset é algo que, no início, é algo que, vamos dizer, trava a maioria das pessoas. Porque eu quero medir, mas eu não tenho os dados brutos, e daí eu tenho preguiça, ou eu não sei fazer esses dados brutos, eu não sei formato, ou coisa desse tipo. E aí, acaba travando todo esse processo ali pra gente iniciar qualquer tipo de avaliação, tá? No nosso caso, o exemplo que eu vou mostrar aqui para vocês, eu tenho um dataset que está pronto. E eu vou dar um exemplo aqui para vocês. Deixa eu só achar aqui o meu querido exemplo. Achei aqui, galera. Então, é o seguinte. E você olhar o que eu tenho. Eu tenho um JSON estruturado. E o que eu tenho nesse JSON? Eu tenho o campo de input e output. Basicamente, é isso que eu tenho. O meu dataset, no final das contas, é um dataset simples que eu criei. E a ideia é que o nosso prompt tenha que analisar...

**[03:37]** um código que a gente vai trazer e mostrar o que ele encontrou de problemas ou qualquer coisa desse tipo. Então, eu tenho um dataset com acho que são 18 exemplos que eu criei. Aqui está um exemplo somente para você entender a estrutura do nosso JSON. Então, eu tenho input, a linguagem é Go, a tarefa é analise e retorne o JSON com os problemas encontrados em findings e um sumário curto, ou seja, um resumo curto. Então, aqui eu tenho o código que ele vai ter que olhar, e eu tenho aqui metadados, que o tópico é um HTTP Client, e a categoria é o quanto essa parada é robusta. E como output, o que ele tem que trazer para mim no final das contas, que eu pedi? Findings e Summary. Então, eu tenho o meu Findings. Então, aqui ele trouxe o Missing, Timeout, a linha 8, Description, o tanto de severidade e etc, etc, que são os Findings que eu tenho. E aqui eu tenho o Summary. Adicionar Timeout via Contexto, checar erros de HTTP e o Redock. Então, ele trouxe Esse exemplo. Então, eu tenho um dataset com diversos casos desse aqui, tá? Ou seja, esses vão ser os meus dados brutos que a gente vai acabar passando para a IA. A IA vai fazer essa nossa tarefa, vai fazer essa análise e vai desenvolver. O grande ponto aí no meio de toda essa história é que para ele fazer essa análise, etc., o que vai acontecer no final das contas? Nós vamos ter que ter um prompt no meio da história.

**[05:09]** E é a partir daí que a gente começa, então, o nosso processo de evaluation. Então, no nosso próximo vídeo, agora que a gente falou de dataset, eu vou mostrar para vocês a código e a gente vai partindo daí.

---

← [Evaluators](../m08-prompt-evaluation/fc06-m08-a05-evaluators.md) · [Entendendo estrutura dos exemplos](../m08-prompt-evaluation/fc06-m08-a07-entendendo-estrutura-dos-exemplos.md) →
