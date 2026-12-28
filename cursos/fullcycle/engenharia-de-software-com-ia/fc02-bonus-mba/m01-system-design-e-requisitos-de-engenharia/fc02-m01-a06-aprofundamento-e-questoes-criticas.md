---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "System design e requisitos de engenharia"
aula: 6
titulo: "Aprofundamento e questões criticas"
duracao: "05:37"
status: transcrita
conteudo_id: 15979
video_id: "1ed3b963-b3a0-4474-bf9d-55aa6c482ccf"
temas: []
---

# Aprofundamento e questões criticas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [System design e requisitos de engenharia](fc02-m01-system-design-e-requisitos-de-engenharia.md)

← [System design](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a05-system-design.md) · [Desafio do system design do Instagram](../m02-estudo-de-caso-instagram/fc02-m02-a01-desafio-do-system-design-do-instagram.md) →

## Resumo da plataforma

### Aprofundamento como teste real de maturidade
Aprofundamento é a etapa em que o desenho inicial deixa de ser apenas coerente no papel e passa a ser tensionado por perguntas difíceis. O objetivo não é complicar artificialmente a solução, mas revelar lacunas de entendimento que não aparecem no diagrama de alto nível. Em entrevistas e em discussões internas de arquitetura, esse processo mede a capacidade de justificar escolhas, reconhecer limites e sustentar trade-offs sob pressão.

### Advogado do diabo no refinamento do design
Assumir o papel de advogado do diabo significa questionar a solução como se você estivesse procurando seus pontos fracos de propósito. Isso existe porque a visão high level normalmente omite conflitos importantes, especialmente os que só aparecem quando se pergunta sobre falha, escala, tecnologia e comportamento operacional. Em vez de aceitar o primeiro desenho como suficiente, o time usa perguntas críticas para descobrir o que ainda precisa ser refinado.

### Banco de dados para geolocalização não é uma escolha genérica
Retomando o fluxo de `register ride`, armazenar a solicitação em persistência comum resolve o registro inicial, mas não necessariamente resolve o problema de matching. Quando o serviço de `Ride Matching` precisa localizar motoristas por proximidade, a escolha do banco passa a depender da eficiência de consultas geoespaciais, e não apenas da capacidade de gravar a ride. Usar um banco relacional para tudo pode ser possível em alguns cenários, mas defender essa decisão exige explicar o impacto sobre performance, modelagem e adequação ao tipo de consulta.

### Separar registro e matching muda o tipo de pergunta técnica
O desenho com `register ride` seguido de um serviço de `Ride Matching` introduz uma fronteira útil para aprofundamento. A partir dela, a discussão deixa de ser “onde salvar a ride” e passa a incluir “como recuperar e processar localização com eficiência”. Essa separação expõe que diferentes partes do mesmo fluxo podem exigir tecnologias distintas, porque o padrão de acesso do registro não é o mesmo do matching.

### Resiliência do fluxo de register ride
Resiliência, nesse contexto, é a capacidade de o fluxo continuar operando de forma aceitável mesmo quando uma parte falha ou fica indisponível. A pergunta crítica não é apenas se o `register ride` funciona em condições normais, mas o que acontece quando ele sai do ar e como o sistema reage sem perder controle da operação. Uma resposta madura precisa considerar comportamento em falha, impacto para o usuário e critérios para recuperação ou cancelamento.

### Indisponibilidade exige política explícita de negócio e sistema
Quando o serviço responsável por registrar a ride fica fora do ar, o problema deixa de ser apenas técnico e passa a afetar diretamente a experiência do usuário. Nesse ponto, a arquitetura precisa responder por quanto tempo a solicitação pode ficar pendente antes de ser cancelada e qual estado intermediário é aceitável. Sem essa definição, o sistema pode parecer disponível na superfície e ainda assim produzir comportamento inconsistente ou confuso.

### Questionar o API Gateway revela profundidade além do diagrama
O API Gateway já fazia parte do desenho anterior; agora o ponto relevante é justificar sua escolha e entender suas implicações. Perguntas como quais serviços ele usa, quais produtos existem no mercado e por que um deles seria adequado mostram se a decisão foi consciente ou apenas decorativa. Citar nomes sem saber o papel operacional do componente enfraquece a solução em vez de fortalecê-la.

### Senioridade aparece na qualidade da justificativa
Senioridade técnica não aparece por usar termos sofisticados, mas por responder com precisão quando a solução é pressionada. Dizer que usaria um banco relacional para geolocalização, por exemplo, pode sinalizar pouca familiaridade com alternativas mais adequadas se a justificativa não sustentar a escolha. O que diferencia níveis de experiência é a capacidade de conectar tecnologia, requisito e consequência prática.

### Buzzwords sem domínio técnico se voltam contra a solução
Buzzword é um termo técnico citado para parecer avançado, mas sem entendimento suficiente para defendê-lo quando surgem perguntas de aprofundamento. Isso é perigoso porque o aprofundamento existe justamente para verificar se a escolha foi feita com critério ou apenas por associação com hype. Em System Design, é melhor usar menos tecnologias e justificá-las bem do que listar componentes modernos sem domínio real.

### Refinamento posterior é parte natural do processo
O primeiro diagrama continua sendo necessário, mas ele não encerra o trabalho de design. Depois que o fluxo principal está claro, surgem perguntas sobre persistência especializada, comportamento em falhas, cancelamento e adequação dos componentes já desenhados. Esse refinamento progressivo transforma uma solução plausível em uma arquitetura tecnicamente defensável.

### Aplicação prática no caso de solicitar corrida
Retomando o cenário de solicitar corrida, o fluxo pode começar com o registro da ride em uma persistência adequada ao comando inicial e seguir para um serviço de `Ride Matching` que consulta dados de localização com outra estratégia. A partir daí, o time precisa revisar o que ocorre se o registro falhar, quanto tempo a ride pode permanecer sem confirmação e como o gateway participa da entrada da requisição. O valor do exercício está em transformar cada bloco do diagrama em uma decisão justificável, e não em um rótulo solto.

## Transcrição

**[00:02]** Agora que a gente entendeu a ideia básica do System Design aqui, a gente vai para um outro ponto que é simplesmente o aprofundamento. O que é um aprofundamento? São questões que a gente tem que levar em consideração e que realmente a gente consegue ver o quão profundo é o seu conhecimento em determinado tipo de assunto. Ou seja, se você estiver numa entrevista, provavelmente vão querer fazer algumas perguntas que acabam sendo mais cabeludas ali pra você. E quanto mais você fala sobre aquilo, mais eles vão querer aprofundar. E normalmente, né, é pegar um ou dois pontos ali de aprofundamento, mas de forma geral, você fazendo isso pra sua empresa, é importante todo mundo sentar, fazer perguntas de aprofundamento, dar uma de advogado do diabo pra que os principais...

**[01:00]** os principais conflitos e pontos que acabaram não sendo levantados nessa visão mais high level, consigam ser pensados a partir de agora. Eu vou dar um exemplo aqui de pergunta. Por exemplo, qual tipo de banco de dados usar ali nesse caso? Pode ser um banco de dados relacional que apenas consegue armazenar a solicitação do Ride, ou eu posso chegar aqui e colocar aqui. Register Ride. Ok? E depois disso, eu gravo isso num banco de dados. Dependendo da situação, eu posso ter um outro serviço aqui chamado do Ride Matching. E aqui no Ride Matching, o que vai acontecer?

**[01:48]** Eu posso pegar os dados daqui, né? para fazer o matching desses dados, mas aqui provavelmente eu vou precisar de um outro tipo de banco de dados, porque para eu fazer matching com um banco de geolocalização, é diferente de eu fazer um matching com um banco de dados relacional diretamente. Então, qual tipo de banco usar? Como garantir resiliência em relação a... o Register Ride. O que acontece se o Register Ride estiver fora do ar? O que acontece?

**[02:35]** Por quanto tempo eu devo cancelar a ride? Legal? Outra coisa aqui que eu posso começar a perguntar. Como funciona a API Gateway? Quais serviços ela vai utilizar? Me fale três tipos, aponte três tipos, três marcas, três marcas de API Gateway.

**[03:21]** Eu posso fazer milhares de perguntas e essas questões de aprofundamento... elas vão mostrar, no final das contas, o quanto você entende daquilo. E, normalmente, essas perguntas e a forma como você responde acabam, De uma forma geral, definindo aí a sua senioridade, Muitas vezes. Às vezes você fala, Ah, eu vou usar um banco relacional para calcular geolocalização, e daí, tipo... A pessoa pode pensar, poxa vida, eu trabalho no Uber, A gente sabe que tem bancos de dados super eficientes para Geolocalização e ele está fazendo eu fazer isso com o MySQL, por exemplo. Então, a gente já sabe que talvez a pessoa não tenha Tido experiência com outros tipos de banco de dados. Então, Essas questões de aprofundamento, elas vão, na realidade, Expor o seu nível de experiência, pelo menos naquele tipo de contexto.

**[04:20]** Então, essas sessões de aprofundamento é onde que você tem Que tomar mais cuidado pra não falar um monte de buzzword, Um monte de palavra aí chique, Que na hora que a pessoa perguntar e pedir pra se aprofundar nisso, você não vai saber, E daí ele vai perceber apenas que você tava querendo chamar atenção E dizer que você tá por dentro dos hypes das tecnologias, tá? Então, essa é a ideia geral aí, pessoal, Da estrutura de como a gente imagina que você deva fazer ali um System Design, Tá? É fácil fazer isso? Não, mas você vai pegando prática. Legal? Então, a partir de agora, no próximo vídeo, Eu vou trazer agora aqui para vocês alguns requisitos funcionais, Principalmente funcionais, sobre o nosso estudo de caso do Uber.

**[05:10]** E a partir disso, eu quero aqui para você, como lição de casa, Que você consiga passar por essas etapas. Quanto mais você conseguir chegar até o final dessas etapas, Mais preparado você vai estar para o evento, Mais você vai aprender no evento e mais você vai poder Comparar a sua solução com a solução de outras pessoas. Beleza? Então, vamos nessa.

---

← [System design](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a05-system-design.md) · [Desafio do system design do Instagram](../m02-estudo-de-caso-instagram/fc02-m02-a01-desafio-do-system-design-do-instagram.md) →
