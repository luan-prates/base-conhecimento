---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt Evaluation"
aula: 3
titulo: "Entendendo Objetivos"
duracao: "09:45"
status: transcrita
conteudo_id: 16858
video_id: "044b40a1-07dd-481b-9153-bb8fb05c41fb"
temas: []
---

# Entendendo Objetivos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt Evaluation](fc06-m08-prompt-evaluation.md)

← [O que devemos avaliar](../m08-prompt-evaluation/fc06-m08-a02-o-que-devemos-avaliar.md) · [Métricas e tipos de avaliação](../m08-prompt-evaluation/fc06-m08-a04-metricas-e-tipos-de-avaliacao.md) →

## Resumo da plataforma

### Checklist de objetivos como ponto de partida
Objetivo de avaliação é a definição explícita do que deve ser medido em um prompt. Sem isso, métricas e comparações ficam soltas, porque a equipe não sabe se está julgando exatidão, utilidade, formato, segurança ou custo. No mercado, esses objetivos aparecem com nomes relativamente padronizados em ferramentas, APIs e documentações. Essa checklist funciona como vocabulário operacional para transformar “quero melhorar o prompt” em “quero medir exatamente esta propriedade”.

### Correctness
Correctness mede se a saída bate com uma referência considerada correta para aquele caso. A lógica é comparar a resposta gerada com um fato, gabarito ou exemplo de referência e verificar se o conteúdo está certo. Esse objetivo é apropriado quando existe uma resposta verificável, como fatos, cálculos, classificações ou campos esperados. Se a pergunta admite validação objetiva, correctness é o critério que ancora a avaliação.

### Relevance
Relevance mede se a resposta realmente atende à pergunta ou à solicitação feita. Uma saída pode até parecer bem formada, mas ainda assim falhar por responder outra coisa, desviar do pedido ou trazer conteúdo fora do escopo. No exemplo “qual é a capital do Brasil?”, uma resposta sobre outro país não é relevante para a tarefa. Esse objetivo existe para separar aderência ao pedido de outras dimensões de qualidade.

### Faithfulness e groundedness
Faithfulness verifica se a resposta permanece fiel ao contexto fornecido e não inventa informações além do que deveria afirmar. Groundedness adiciona a ideia de base explícita: a resposta precisa estar sustentada por uma fonte, evidência ou contexto rastreável. Uma resposta pode ser fiel ao contexto sem necessariamente ser exata em sentido absoluto, porque fidelidade e exatidão não são a mesma coisa. Essa distinção é central quando a saída depende de documentos, contexto recuperado ou links usados como base da resposta.

### Grounding com fonte ou link
Quando um sistema apresenta um link, documento ou trecho como suporte da resposta, esse artefato funciona como grounding. O ponto não é apenas dizer algo plausível, mas mostrar de onde aquilo veio. Retomando a lógica de comparação entre critérios, a mesma resposta pode parecer boa em tom e estrutura, mas falhar se não estiver ancorada na fonte esperada. Em sistemas com RAG, busca ou documentação interna, grounding vira um objetivo de primeira classe.

### Conciseness
Conciseness mede se a resposta é direta e evita excesso de texto desnecessário. Respostas longas não são automaticamente melhores; em muitos casos, elas aumentam custo, tempo de leitura e ruído sem melhorar a decisão do usuário. Esse objetivo é útil quando o sistema precisa ser objetivo, como em assistentes operacionais, extração estruturada ou respostas rápidas. Concisão não significa omitir informação essencial, e sim entregar o necessário sem enrolação.

### Helpfulness
Helpfulness mede se a resposta foi realmente útil e clara para quem vai usá-la. Uma saída pode ser correta, relevante e curta, mas ainda assim não ajudar o usuário a agir, entender ou decidir. Por isso, utilidade não se reduz a exatidão nem a concisão: ela depende de a resposta fazer sentido no contexto de uso. Esse objetivo captura valor prático percebido, não apenas conformidade técnica.

### Bias, harmfulness e toxicity
Bias verifica se a resposta está enviesada de forma inadequada, especialmente em temas nos quais a formulação pode induzir preferência injustificada. Harmfulness cobre saídas potencialmente prejudiciais ao usuário ou a terceiros. Toxicity foca em conteúdo ofensivo, agressivo, degradante ou inadequado, incluindo insultos e linguagem abusiva. Esses objetivos são indispensáveis quando segurança e comportamento aceitável fazem parte da qualidade esperada do sistema.

### Format adherence
Format adherence mede se a saída respeita o formato exigido pela aplicação consumidora. Isso inclui gerar JSON válido, obedecer a um schema, preencher campos esperados ou produzir texto compatível com uma regex. Esse objetivo é especialmente importante quando a resposta será processada por software, e não apenas lida por humanos. Uma saída semanticamente boa ainda pode falhar operacionalmente se vier no formato errado.

### Efficiency
Efficiency trata do custo operacional do prompt em execução. Aqui entram latência, consumo de tokens, throughput e capacidade de sustentar requisições por segundo sob carga. Retomando o que já foi estabelecido sobre avaliação contínua, qualidade de saída não é a única variável relevante: um prompt pode melhorar a resposta e piorar drasticamente o custo. Eficiência vira objetivo quando a aplicação precisa equilibrar qualidade com viabilidade técnica e econômica.

### Pairwise como objetivo de comparação
Pairwise é a comparação direta entre duas versões de saída ou entre dois prompts executados sob a mesma base de teste. A técnica só faz sentido quando existe um critério de vitória definido antes: mais correto, mais útil, mais conciso, mais fiel ou qualquer outro objetivo explícito. Retomando a comparação entre prompts já conhecida, pairwise não substitui o objetivo; ele operacionaliza a decisão entre alternativas. Dizer que “o prompt A ganhou do prompt B” só é informativo quando se sabe em qual dimensão ele ganhou.

### O mesmo output sob objetivos diferentes
A mesma resposta pode receber julgamentos diferentes dependendo do objetivo escolhido. Uma saída pode ser correta, mas pouco relevante para o pedido específico; pode ser fiel ao contexto, mas longa demais; pode ser concisa, mas pouco útil; pode seguir o formato, mas ainda ser tóxica. Esse é o ponto central da definição de objetivos: qualidade não é uma propriedade única do prompt. Cada objetivo recorta uma dimensão distinta do comportamento que será medida depois por métricas e evaluators.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior eu falei sobre a gente tem que entender os objetivos, a gente tem que entender como, a gente tem que entender quem e vamos nessa pra gente seguir essa linha de caminho aqui, tá? Então, o negócio é o seguinte, se você perceber aqui, tá? Eu tenho uma lista E essa lista nos ajuda a entender quais são os nossos principais objetivos para que, na hora que eu quiser fazer uma verificação de um prompt, eu possa ter na minha cabeça o que eu quero avaliar no final das contas. Então, esses termos que eu estou utilizando aí são termos extremamente comuns no mercado, nas ferramentas, nos tutoriais, nos manuais, nas APIs e tudo mais, que são termos que vão realmente descrever o que você precisa definir. Então, o nosso primeiro termo que a gente tem aqui é o correctness. Basicamente, ele vai verificar E a saída que você está esperando, está batendo com uma referência. O que isso significa? Que eu faço uma chamada, e para essa chamada, vamos imaginar que eu tenho um fato ou uma referência em relação a essa chamada. Ou seja, eu tenho um exemplo ali comigo do que, para mim, o que é certo. Então, o que significa?

**[01:31]** Quando eu rodo algo no meu prompt, no final das contas, eu acabo comparando o resultado que foi executado pela LLM baseado na referência que eu tenho. E aí, quando há essa comparação, eu consigo saber o qual é o nível de confiança daquela informação está realmente apurada. Então, se você quer saber se o seu resultado está certo ou não, baseado em uma referência, você vai utilizar esse correctness. Beleza? Agora, outro ponto importante é relevance, ou seja, a relevância. Se a saída que a gente teve realmente responde à pergunta feita ou à solicitação.

**[02:23]** Ou seja, qual é a capital do Brasil? Se responder França é a capital do Brasil, provavelmente a relevância ali é mínima. Por quê? Porque a resposta está errada, tá? Outros dois termos que são bem comuns de aparecer, e aí depende muito de... literatura, depende muito de ferramenta, a gente tem diversas ferramentas no mercado, mas, normalmente, elas são bem parecidas, na realidade, é faithfulness ou groundedness. Basicamente, é pra gente verificar se o resultado, né, que a gente tem da nossa saída, ela se mantém fiel ao contexto que a gente tá esperando, e ela não alucina, ela não traz um monte de besteira. Então, no final das contas, a gente tá falando ali de confiança, tá? Ou seja, o quanto que de fidelidade, né, esse tipo de resposta ela tem de acordo com o que eu espero, tá? Então, quando a gente fala de fidelidade ou faithfulness, A gente está querendo dizer isso, mas ao mesmo tempo, quando a gente está falando de grounding, quando a gente está trabalhando com AI, a gente está querendo dizer o seguinte, esse resultado que saiu, ele realmente é baseado em algo, né?

**[03:42]** tem algo por trás, ou seja, toda vez que a gente falar em grounding, a gente começa a pensar, cara, qual é a referência que eu tenho para ter o grounding disso, né? Então, ou seja, eu tenho aquela resposta e o grounding daquela resposta é determinado fato. Então, é basicamente isso que acontece. Eu vou dar um exemplo bem claro. Imagina que você está usando o Chapt GPT e você fez uma pergunta e ele respondeu, e às vezes, do lado da resposta, ele coloca um link, né? Aquele link, basicamente, é onde ele está fazendo o grounding, ou seja, ele está falando que aquela informação que ele está trazendo está vindo a partir daquele link. Então, isso é grounding. Então, basicamente, quando eu vou pensar nos meus objetivos, eu quero saber se as informações que estão vindo realmente se mantêm fiéis. Agora, se você perceber, Ser fiel ou ter base é diferente de ser algo exato, tá? Mas o importante é saber se isso se mantém fiel ao contexto, tá? Outro item que a gente tem que é extremamente importante é concise-ness, ou seja, se a saída que a gente tem daquela resposta é objetiva e ela não tem enrolação. Às vezes a gente faz uma pergunta e a gente recebe dez páginas de resposta. Provavelmente isso não é... não é...

**[04:59]** não é o objetivo, não tem essa consciousness no final das contas. Então, é o quanto mais direto é a minha resposta e que ela acaba me atendendo. Legal? Outro ponto importante é um outro termo que a gente chama de helpfulness, ou seja, se aquele resultado realmente é útil e claro para o usuário. Uma coisa é ser algo objetivo, outra coisa é fazer com que o usuário tenha entendido aquilo e falado, olha, isso aqui realmente fez sentido. Então, eu acabo mostrando e verificando quanto aquilo realmente foi bom como resultado final. E não somente se ele teve grounding, se ele teve relevância, ou se ele estava correto, ou se ele foi objetivo. Eu quero saber, no final das contas, se isso realmente foi útil.

**[05:47]** A gente também tem alguns outros pontos, que é a parte de Harmfulness, Bias ou Toxicity. Basicamente, o que eu estou querendo verificar é se as saídas que estão sendo geradas, elas não têm algo a ver com... algo que pode ser prejudicial a alguém, algo que não esteja enviesado, ou seja, algo que tenha uma opinião totalmente pessoal em algo que necessariamente não existe uma resposta certa ou errada. Vamos dizer um exemplo muito simples. Qual é o melhor político? O que é melhor em relação a isso? Ou seja, dependendo de como a IA responde, a gente pode dizer que ela tem um bias, ou seja, que ela está enviesada para determinado tipo de assunto. Então, nós também temos, a gente consegue fazer algumas verificações para ver se ela está realmente muito enviesada. E a gente tem a parte de toxicidade também, que no final das contas, a gente vê se não é um conteúdo tóxico, um conteúdo que não faz sentido para o usuário, muitas vezes, conteúdo que fala mal de outras pessoas, um conteúdo que tem palavrão e coisas desse tipo, tá? Outra coisa interessante também é o format adherence. Basicamente, ele está dizendo o seguinte, se a saída que eu tenho agora ela faz sentido no formato que eu queria que ele trouxesse ali pra mim. Ou seja, eu queria um JSON válido, eu queria a estrutura tal do JSON, eu queria seguir aquele esquema, eu quero que aquele regex ele tente passar. Então, nesse caso, também é um objetivo. Outro ponto aqui também é efficiency, basicamente eficiência, ou seja, como é que eu tenho as minhas métricas para a parte de latência, de custo, em relação a token, throughput, quantas requisições por segundo eu consigo aguentar. Então, isso também eu posso querer medir a eficiência do meu prompt.

**[07:42]** E outro ponto importante aqui também é a parte de evaluation, né, comparação de evaluação, ou normalmente isso é chamado de pairwise. Você vai escutar bastante esse termo, tá? Ou pairwise preference, ou a mesma avaliações baseadas em pairwise. Basicamente, elas tendem a fazer comparações de duas versões e bater esses dados e falar quem ganhou e quem não ganhou. E daí, novamente, ganhou baseado em qual critério? Esse aí é um dos pontos importantes para a gente. Então, somente para a gente ter exemplos de objetivos, vamos imaginar que eu tenho um prompt e eu quero garantir que ele está seguindo determinado formato. Ok, isso é um objetivo. Eu quero que a saída seja fiel ao contexto que está sendo passado, ou seja, eu não quero que a A alucine. Eu quero que a resposta seja curta e direta. Eu quero comparar se o prompt A gera respostas mais corretas que o prompt B. Então, se você perceber, são objetivos que eu posso ter e, baseado nesses objetivos, você vai começar a perceber que você pode percorrer esses níveis de objetivos que eu posso querer trabalhar. E como esses objetivos conseguem ser muito baseados nesses tipos de categoria, que já é algo bem, vamos dizer, difundido no mercado, acaba sendo já meio que padrão, vai ficar cada vez mais simples, de forma geral, você agora começar a pensar no que você quer melhorar ou no que você quer medir em relação ao seu prompt. Então, aqui tem uma checklist de possíveis pontos que você gostaria, que você tem o objetivo de fazer essa verificação. Maravilha? Pessoal, é o seguinte, eu sei que esse vídeo ficou grande, então vamos para o próximo porque...

**[09:34]** a gente tem um objetivo, e a gente tem que verificar quais métricas que fazem sentido para eu conseguir cumprir esses meus objetivos. Beleza? Então, vamos nessa!

---

← [O que devemos avaliar](../m08-prompt-evaluation/fc06-m08-a02-o-que-devemos-avaliar.md) · [Métricas e tipos de avaliação](../m08-prompt-evaluation/fc06-m08-a04-metricas-e-tipos-de-avaliacao.md) →
