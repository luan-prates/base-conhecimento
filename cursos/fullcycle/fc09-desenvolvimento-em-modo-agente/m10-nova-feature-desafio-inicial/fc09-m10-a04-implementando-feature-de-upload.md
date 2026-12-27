---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Nova feature - desafio inicial"
aula: 4
titulo: "Implementando feature de upload"
duracao: "10:27"
status: transcrita
conteudo_id: 17992
video_id: "df19064b-9ba2-4bac-a2a0-51f83b676b64"
temas: []
---

# Implementando feature de upload

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Nova feature - desafio inicial](fc09-m10-nova-feature-desafio-inicial.md)

← [Geração de script de assets](../m10-nova-feature-desafio-inicial/fc09-m10-a03-geracao-de-script-de-assets.md) · [Validando imlpementação](../m10-nova-feature-desafio-inicial/fc09-m10-a05-validando-imlpementacao.md) →

## Resumo da plataforma

### Harness como camada principal de execução
O harness define como a implementação e a avaliação são orquestradas entre agentes, e isso pesa mais do que o nome do plugin ou do framework usado. Ferramentas como Codex, Cloud Code, Open Code ou outras variam no formato, mas a diferença relevante está no processo que você monta em volta delas. Quando o fluxo depende de contrato, fases de validação e interrupção controlada para correção, o valor está na engenharia do processo, não na interface da ferramenta.

### Skills customizadas e contrato como critério de qualidade
Retomando o uso do `contract.md`, o ponto novo aqui é que ele deixa de ser apenas documentação e passa a orientar a verificação entre agentes. Skills customizadas existem porque fluxos genéricos não cobrem igualmente bem projetos com restrições específicas, como validações contratuais entre implementação e avaliação. Se o seu critério principal é aderência ao contrato, uma automação pronta pode ser insuficiente mesmo quando oferece recursos avançados, como workflows ou superpowers.

### Interromper o fluxo para corrigir o agente
Implementação assistida por agentes não é um pipeline intocável; ela precisa admitir interrupção quando o sistema entra em padrões repetidos de erro. Parar a execução para ajustar o agente, a skill ou o ambiente evita que o processo continue desperdiçando contexto, tempo e custo na mesma falha. Esse controle é parte de arquitetura de software aplicada ao fluxo de desenvolvimento, porque transforma tentativa e erro em aprendizado operacional.

### Subagentes e isolamento da janela de contexto
O uso de subagentes reduz a pressão sobre a janela de contexto principal e separa responsabilidades dentro do fluxo. Um agente pode implementar a feature enquanto outro avalia, sem misturar raciocínios, logs e artefatos no mesmo espaço de execução. Esse isolamento melhora rastreabilidade e permite inspecionar etapas específicas, como a avaliação da parte 3, sem perder o controle do processo maior.

### Implementação seguida de avaliação estruturada
O ciclo `implement feature` produz uma primeira entrega que só ganha valor real depois de passar por um evaluator. O evaluator faz o dispatching da etapa de verificação, confere fases, checa aderência ao contrato e consolida um relatório com status como `clean`, `fail`, `block` ou necessidade de revisão manual. Quando os itens passam, isso indica conformidade processual; ainda assim, a inspeção humana continua necessária para validar se o resultado corresponde à intenção de produto e de interface.

### Avaliação automatizada com arquivos temporários e Playwright CLI
Na verificação da feature de upload, o evaluator cria arquivos temporários para confirmar o comportamento do fluxo e aciona o Playwright CLI para executar testes. Isso mostra que a avaliação não depende apenas de leitura estática de código: ela também observa efeitos concretos da implementação. Em upload, esse tipo de checagem é especialmente útil porque valida integração entre interface, envio de arquivo e resposta do sistema.

### Escolha do modelo no evaluator
O evaluator nem sempre precisa usar o modelo mais caro ou mais inteligente disponível. Quando a tarefa é predominantemente checklist, conferência de critérios e leitura de resultados, modelos mais baratos podem entregar velocidade melhor com custo menor de tokens. A escolha do modelo, portanto, é uma decisão de engenharia operacional: usar capacidade máxima em toda etapa pode degradar tempo de execução sem ganho proporcional de qualidade.

### Maturidade do projeto reduz atrito operacional
No início, o esforço maior não está em programar a feature, mas em estabilizar testes, assets, scripts, ambiente e CI/CD. Depois que essa infraestrutura atinge maturidade, os ajustes grosseiros diminuem e o fluxo com agentes fica mais previsível e fluido. O ganho de escala vem justamente desse investimento inicial: criar o “framework em volta do Hello World” custa mais no começo, mas reduz fricção nas próximas entregas.

### Aprovação automática não substitui revisão de resultado
Um relatório com 19 itens aprovados e atributos de qualidade em estado `clean` indica que o processo executou corretamente os critérios definidos. Isso não garante, por si só, que a solução final corresponda exatamente ao que se imaginava, especialmente quando a especificação foi gerada de forma mais automática ou quando a referência visual não foi detalhada o suficiente. A validação final precisa comparar implementação, documentação, design esperado e pull request gerada.

## Transcrição

**[00:00]** Bom, pessoal, eu acho que chegou a hora da gente fazer o nosso processo de implementação agora. Então, o que eu vou fazer? Eu vou dar um implement e evaluate, por enquanto. E vou passar qual é a feature que eu vou trabalhar, que é a minha feature 3. Vou passar aqui também qual é o meu PRD. E vou mandar ver aqui para esse cara trabalhar. E agora a gente vai ter que esperar, provavelmente eu vou dar várias pausas aqui para a gente ir entendendo e toda vez que tiver problema começar a acontecer algumas coisas, eventualmente a gente pode até interromper o desenvolvimento da feature para arrumar, ajustar o nosso agente ou qualquer coisa desse tipo. Para quê?

**[00:49]** Para que ele fique evitando de cair sempre no mesmo erro. Então, basicamente a partir de agora a gente vai ver que o que a gente fez... Se o que a gente fez está fazendo sentido para o nosso agente ou se ele vai começar a bater cabeça agora no meio de toda essa história. E aqui ele já saiu criando o arquivo de orquestração. E daí, aqui ele subiu um agente de implementação, tá? Somente para você saber, galera, cada harness é diferente. Se você pegar o Codex, ele é de um jeito, o Cloud Code é do outro, o Open Code é do outro. Se você pegar o Anti-Gravity, se você pode pegar o que for, o que acontece é que cada cara funciona diferente.

**[01:35]** Por exemplo, o Cloud Code, nessas últimas versões dele, ele tem um esquema de workflow que você pode fazer, cria um workflow onde ele vai soltar um monte de agentes para fazer várias tarefas massivas, mas ele também tem uma parada chamada de superpowers, que ele ajuda você a criar a especificação, que ele ajuda você a fazer a avaliação, basicamente o que a gente está fazendo aqui, ele tem plugins que dá para fazer. Por outro lado, o que a gente percebe é o seguinte, tudo que é igual para todo mundo, provavelmente... acaba sendo algo que se é igual para todo mundo, é fácil para todo mundo e nada é igual. Então, por isso que esse exemplo dessas skills que a gente está trabalhando, por exemplo, elas são, vamos dizer, custom made, eu criei, né? Para o exemplo desse curso, é importante você saber para você criar a sua.

**[02:29]** Você pode usar de outro cara, você pode usar do cloud. Por exemplo, esse cara aqui, ele usa um contrato entre eles para conseguir fazer as verificações. Então, ele toma cuidado com alguns outros aspectos que, por exemplo, um superpower, pelo menos em alguns pontos, ele não trata. Por quê? Porque, para mim, nesse caso, o meu ponto importante é o meu arquivo de contrato. Um superpower não tem isso. Então... Esse aí que eu acho que são os pontos que a gente sempre tem que levar em consideração. Ferramentas, skills, plugins, todos esses tipos de coisa, cada dia vai ter coisa nova, entendeu? Por isso que, para mim, o importante não é você ficar apegado ao spec writer. PRD writer e etc. O que eu quero que você entenda aqui nesse ponto é que o processo de harness, ele acaba sendo muito mais importante do que necessariamente...

**[03:23]** o framework SDD, o plugin que você vai usar para gerar especificação e etc. Perceba que essas interações que a gente está fazendo entre as features, elas acabam sendo, às vezes, mais importantes que o desenvolvimento porque o agente, cada dia, ele está mais inteligente para criar. Agora, esses ajustes que a gente vai fazendo, essas decisões que a gente vai tomando, isso aí faz parte de arquitetura de software, entender um pouco mais de desenvolvimento, entender um pouco mais de sistema operacional e é nesse ponto que você, desenvolvedor, se garante no seu emprego, porque senão você não precisaria nem estar trabalhando nos dias de hoje. Então, o importante de tudo nesse aspecto é o que eu faço entre interações, o que eu faço entre as features, porque não existe mágica.

**[04:10]** Se você comparar isso com o nosso capítulo de SDD, ali foi um comando rodado após o outro. Sem nada. Aqui a gente já está sendo mais criterioso, e eu poderia ser muito mais na realidade, é que a nossa ideia aqui é dar essa passada geral para você entender que a mágica por trás não existe, mas também que a gente tem que ser ágil e que grande parte do tempo a gente não passa programando, a gente passa preparando o ambiente. Agora uma coisa que é interessante é que conforme você vai chegando no nível de maturidade do seu projeto, o que vai acontecer é que cada vez menos ajustes, menos ajustes desses mais grosseiros vão ser necessários, porque o projeto já chegou num nível de estabilidade.

**[05:01]** onde os testes estão rodando, onde assets estão prontos, onde subir e descer scripts, subir e descer ambiente está funcionando, a parte de CI, CD, etc. já estão estáveis, rodando. Então, no começo do projeto, você vai gastar tempo, você vai bater cabeça até isso estabilizar. Quando isso está estável... você vai começar a perceber que cada vez acaba ficando mais simples e mais fluido o processo. Agora, esse boost inicial dá trabalho. Sabe aquela história de escrever um Hello World com uma linha fácil? Agora, criar um framework em volta para gerar um Hello World dá muito mais trabalho, mas a infraestrutura que você cria em volta disso vai possibilitar você escalar esse processo.

**[05:52]** E é a ideia que a gente está trabalhando aqui. Beleza? Então agora temos que aguardar ele desenvolver. Tem um subagente que está desenvolvendo esse cara aqui, né? Da mesma forma como outros plugins, outros frameworks vão trabalhar, sempre a ideia principal é trabalhar realmente com o subagente para evitar que ele utilize a janela de contexto principal, né? E vamos aguardar aí ver como é que esse cara está se saindo. Bom, pessoal, aqui o negócio é o seguinte. Ele deu que ele conseguiu fazer o primeiro ciclo, que é o Implement Feature, e conseguiu passar nas cinco fases e etc., verificando o contrato. Agora, ele vai fazer o Dispatching do Evaluator, que é esse cara aqui que realmente vai conseguir verificar se tudo que aconteceu realmente funcionou e se a Feature está funcionando e etc.

**[06:48]** Então, vamos ver o que acontece até agora. Aparentemente, nenhum problema, nenhum erro, mas vamos ver como é que a coisa se porta daqui para frente. Bom, pessoal, só para vocês irem pegando uma atualização aqui parcial, eu estou acessando aqui no agente que está fazendo a avaliação na parte 3. Então, não estou no agente principal, estou no subagente vendo o que ele está escrevendo. Por enquanto, as coisas aqui estão passando. Mas depois a gente vai dar alguma olhada no que ele pode estar sofrendo ou coisas desse tipo. Ele cria vários arquivos temporários para confirmar o upload. Então, basicamente, já trabalhando. Está chamando o Playwright CLI para fazer os testes.

**[07:34]** Então, vamos aguardar aqui o nosso querido evaluator para ver como é que ele está se saindo. Uma outra coisa interessante nesses aspectos, que vale muito, mas muito a pena você considerar é... ver se realmente esse agente evaluator, ele precisa ser um modelo extremamente inteligente. Nesse caso aqui, ele está pegando o default e ele está pegando o opus, entendeu? Mas eventualmente um Sonnet aqui, ou se eu fosse utilizar, estou falando aqui de modelos antropológicos, mas mesmo que fosse em relação à parte do GPT, por exemplo, você pode, dependendo da situação, utilizar modelos mais baratos para avaliação. Porque basicamente o que ele vai fazer é checklist. Então, isso pode ficar mais rápido e mais barato ali em relação a fazer toda essa parte de avaliação, tá?

**[08:22]** Então, tá aqui um ponto importante porque da forma como está aqui rodando com X-High, por exemplo, ele vai demorar bastante aí para rodar, tá? Então, esse aí é um aspecto e você pode fazer eventualmente, no caso... de, sei lá, Cloud Code, por exemplo, na própria skill você pode setar qual é o modelo que você quer rodar na hora de lançar um agente ou qualquer coisa desse tipo, tá? Então, isso é importante em relação à parte de velocidade, dinheiro, tokens e tudo mais. Então, essa é uma observação aí que eu não posso deixar de fazer para você. E finalmente, ele trouxe aqui para mim, ó. Evaluator, Returned Clean, os 19 itens passaram, todos os atributos de qualidade passaram, não tive nenhum fail, block, manual e etc.

**[09:09]** E ele gerou o relatório aqui para mim. Agora, uma coisa é o que ele está colocando, outra coisa é o que a gente vai ver na hora que o desenvolvimento. Vamos imaginar para ver se ele fez da forma como eu imaginava, apesar de que eu não quero exigir muito dele nesse momento, porque quando eu fiz a geração da documentação da Feature 03, Eu pedi para ele fazer meio que no piloto automático. Então, se não estiver legal do jeito que eu estou querendo, também, principalmente, é culpa minha, porque ele está fazendo como a especificação ali está mandando, Tá? Outra coisa importante, eu não passei uma tela, né? Como base para ele fazer exatamente como eu estava imaginando, né? Na realidade, eu passei sim, né? Na parte do Design System, eu tenho ali as telas, etc.

**[09:59]** Vamos ver como é que vai ficar, né? Vamos ver. Ele mudou aqui, né? No Journal Upload, etc. E vamos aguardar agora ele terminar as documentações finais. Ele criou uma pull request, e aqui para a gente ver como é que toda essa parada vai funcionar. Eu vou fazer o seguinte então, no próximo vídeo a gente continua, e ver como é que tudo isso ficou ali para a gente.

---

← [Geração de script de assets](../m10-nova-feature-desafio-inicial/fc09-m10-a03-geracao-de-script-de-assets.md) · [Validando imlpementação](../m10-nova-feature-desafio-inicial/fc09-m10-a05-validando-imlpementacao.md) →
