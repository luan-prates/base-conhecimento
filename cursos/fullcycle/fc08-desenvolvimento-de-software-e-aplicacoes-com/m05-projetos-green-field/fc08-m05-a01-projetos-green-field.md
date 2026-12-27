---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projetos green field"
aula: 1
titulo: "Projetos Green Field"
duracao: "02:53"
status: transcrita
conteudo_id: 17567
video_id: "43a9ba61-a7fc-4a5b-a01d-a51392ef1ddd"
temas: []
---

# Projetos Green Field

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projetos green field](fc08-m05-projetos-green-field.md)

← [Código-fonte: Streamtube](../m04-material-e-codigo-fonte/fc08-m04-a07-codigo-fonte-streamtube.md) · [Abordagem padrão dos nossos frameworks](../m05-projetos-green-field/fc08-m05-a02-abordagem-padrao-dos-nossos-frameworks.md) →

## Resumo da plataforma

### Greenfield e legado exigem estratégias diferentes
Projeto greenfield é aquele iniciado do zero, sem código pré-existente, restrições arquiteturais herdadas ou convenções já consolidadas no repositório. Isso muda completamente a forma de usar IA, porque as primeiras decisões definem estrutura, organização e direção técnica do sistema. Em contraste, um sistema legado já impõe limites, integrações e padrões que condicionam qualquer automação. Por isso, iniciar com IA em greenfield não é o mesmo problema de introduzir IA em uma base já existente.

### O problema real no dia zero do projeto
Abrir um projeto do zero com IA cria uma dúvida prática: quanto delegar e quanto controlar manualmente. O erro comum é tratar essa decisão como binária, como se houvesse apenas duas opções válidas. Na prática, o início do projeto exige calibragem, porque tanto o excesso de controle quanto a delegação ampla demais podem aumentar o custo total do trabalho. O objetivo não é “usar IA ao máximo”, mas reduzir esforço real sem perder qualidade operacional.

### O extremo do microgerenciamento manual
Um dos extremos improdutivos é usar IA enquanto se controla manualmente cada detalhe trivial, como pedir criação de pasta por pasta ou conduzir o bootstrap em granularidade excessiva. Esse comportamento preserva sensação de controle, mas reduz o ganho de automação justamente na fase em que a repetição estrutural é maior. O resultado tende a ser uma interação cara em tempo e atenção, com pouco retorno proporcional. Quando a IA só executa microtarefas isoladas, ela vira uma interface lenta para comandos que o desenvolvedor já saberia aplicar diretamente.

### O extremo de ignorar a IA no começo
O outro extremo é não usar IA no início, construir uma base inteira manualmente e só depois tentar incorporá-la ao fluxo. Essa escolha evita o risco de automação prematura, mas desperdiça oportunidades importantes no bootstrap do projeto, quando muitas decisões ainda estão abertas e a estrutura ainda é barata de ajustar. Além disso, adiar o uso da IA pode concentrar trabalho repetitivo justamente na fase em que o projeto mais se beneficia de aceleração. O custo aparece como esforço manual acumulado e menor experimentação inicial.

### Equilíbrio entre automação e controle
O ponto de equilíbrio está em usar IA de forma estratégica, não total. Controle continua necessário nas decisões que moldam arquitetura, convenções e direção do projeto; automação faz mais sentido nas partes repetitivas, estruturais ou facilmente verificáveis. Esse equilíbrio evita dois desperdícios ao mesmo tempo: o desperdício de revisar demais o que foi automatizado sem critério e o desperdício de fazer manualmente o que poderia ser gerado com segurança. A escolha correta depende do contexto, não de uma regra fixa.

### Custo oculto: tempo, tokens e esforço cognitivo
Usar IA sem estratégia pode aumentar o tempo de execução, o consumo de tokens e o custo financeiro, mesmo quando a sensação inicial é de produtividade. Isso acontece porque automação mal calibrada gera mais idas e vindas, mais revisão e mais coordenação entre o que foi pedido e o que realmente era necessário. Há também um custo cognitivo: o desenvolvedor precisa avaliar, corrigir e reconduzir a geração. Se a revisão passa a custar mais do que a execução manual, a automação deixou de ser vantajosa.

### Bootstrap do projeto como decisão técnica
Bootstrap é a etapa inicial em que a aplicação ganha sua primeira estrutura operacional: diretórios, convenções, base de código e ponto de partida para evolução. Em projetos greenfield com IA, essa fase merece atenção especial porque define o quanto o restante do desenvolvimento será fluido ou custoso. Um bootstrap bem conduzido cria uma fundação coerente para o trabalho posterior; um bootstrap mal delegado gera retrabalho logo nas primeiras iterações. A decisão central não é apenas como começar, mas como começar sem criar dependência improdutiva da IA nem desperdiçar sua capacidade de aceleração.

### Uso estratégico da IA no início do projeto
A melhor abordagem inicial é tratar a IA como instrumento de apoio orientado por intenção clara, e não como substituta automática do processo inteiro. Isso significa escolher conscientemente onde ela agrega velocidade, onde ela precisa de supervisão próxima e onde o trabalho manual ainda é mais eficiente. Como não existe regra absoluta para iniciar um projeto novo, o critério prático é comparar custo de geração, custo de revisão e valor da automação em cada tipo de tarefa. Quando essa relação é favorável, a IA ajuda; quando não é, ela só adiciona atrito.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente entendeu e a gente viu mais sobre Skills e tudo mais, chegou a hora de a gente começar a falar sobre desenvolvimento realmente das nossas aplicações. A gente tem bastante coisa ainda para ver em relação a outros blocos para que a gente consiga criar e desenvolver aplicações de uma forma mais geral e completa na hora que a gente está trabalhando com o IA. Por outro lado, existem alguns fundamentos que é o que eu estou querendo passar aqui. Um ponto importante que a gente tem que entender é que existe uma diferença brutal, gigante, entre você desenvolver uma aplicação Greenfield, uma aplicação que é completamente do zero, e você desenvolver uma aplicação que já existe legada a aí no seu sistema, no seu projeto, aí da sua empresa. E essas abordagens mudam de uma forma muito forte. Então, eu quero começar aqui nesse capítulo para que a gente fale sobre o desenvolvimento de novas aplicações. Ou seja, vou abrir um projeto do zero, o que eu devo fazer? E por que eu estou dizendo isso? Muitas vezes, quando você está trabalhando com o IA, Às vezes a gente quer ir para dois opostos, vamos dizer, para o 8 ou para o 80. Ou eu começo a pedir para criar pastinha por pastinha ali na minha máquina, ou eu peço para não fazer nada e eu saio desenvolvendo tudo e depois que eu tenho uma base ali da minha aplicação, aí eu começo a utilizar a inteligência artificial. Então, aqui nesse nosso bate-papo, a nossa ideia é a gente tentar equilibrar e entender as possibilidades que a gente tem, porque não existe uma regra absoluta de como você deve iniciar um novo projeto. O que eu posso dizer para você é que sempre quando eu comecei uma aplicação do zero,

**[02:04]** a partir do momento que eu comecei a trabalhar com o IA, eu comecei a me sentir meio perdido pensando o seguinte, poxa, eu estou usando o IA e eu estou fazendo um monte de coisa manual, mas ao mesmo tempo eu comecei a perceber que quando eu estava utilizando o IA e não estava fazendo isso de forma manual, eu senti que eu estava demorando mais, estava gastando mais tempo e provavelmente mais token, mais dinheiro e tudo mais, tá? Então, a gente tem que entender que existem algumas abordagens que você pode escolher uma delas e eu vou trazer aqui algumas sugestões e também trazer da forma de como que eu trabalho no dia a dia com os meus projetos, tá? Então, no próximo vídeo, a gente vai falar sobre essas abordagens e a gente vai ver um pouco de código e etc. Então, vamos nessa!

---

← [Código-fonte: Streamtube](../m04-material-e-codigo-fonte/fc08-m04-a07-codigo-fonte-streamtube.md) · [Abordagem padrão dos nossos frameworks](../m05-projetos-green-field/fc08-m05-a02-abordagem-padrao-dos-nossos-frameworks.md) →
