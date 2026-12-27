---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 2
titulo: "Revisando workflow de planejamento da fase"
duracao: "08:05"
status: transcrita
conteudo_id: 17940
video_id: "5fde25ff-fc20-4b75-bbae-bfe944a03751"
temas: []
---

# Revisando workflow de planejamento da fase

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Introdução ao novo clico de desenvolvimento com IA](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a01-introducao-ao-novo-clico-de-desenvolvimento-com-ia.md) · [Entendendo workflow de desenvolvimento expandido](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a03-entendendo-workflow-de-desenvolvimento-expandido.md) →

## Resumo da plataforma

### Limites do planejamento de fase em uma única execução
Retomando o planejamento de fase já usado no back-end, a abordagem concentrava contexto, validação, pesquisa, decomposição de Step Implementations, definição de ações técnicas e geração de testes em uma única skill. Esse desenho funciona quando o escopo é relativamente controlado, porque produz um documento Markdown consolidado com entregáveis, critérios de aceitação e especificações técnicas. O problema aparece quando o processo cresce: a skill passa a carregar responsabilidades demais e perde flexibilidade para adaptação.

### Estrutura do plano consolidado
O documento final reúne o mapeamento do que será implementado, incluindo arquivos, configurações, testes e artefatos técnicos como modelagem de dados, contrato da API, matriz de autorização, catálogo de erros e eventos de serviços em background. Esse formato é útil porque transforma o planejamento em um guia operacional para execução com IA. A limitação não está no artefato final em si, mas no fato de todo o raciocínio intermediário ficar comprimido em uma única passagem.

### Janela de contexto e crescimento do projeto
Quando o projeto acumula fases, arquivos e decisões, executar todo o planejamento de uma vez aumenta a pressão sobre a janela de contexto. Mesmo usando modelos com inferência mais alta, parte desse consumo pode ser desnecessária, porque informações de etapas distintas são processadas juntas sem necessidade imediata. Separar o fluxo reduz o volume por execução e melhora o foco de cada etapa.

### Granularidade e capacidade de revisão
Um processo pouco granular permite revisar apenas o resultado final, mas não expõe claramente o que foi validado, pesquisado ou decidido em cada momento. Isso reduz a auditabilidade do plano e dificulta confrontar decisões intermediárias com o contexto original. A cadência mais fina corrige esse problema ao introduzir pontos explícitos de revisão entre as etapas.

### Expansão para front-end
Lembra do workflow anterior, orientado ao back-end? Ao incluir front-end, o planejamento da fase precisa considerar também as camadas e decisões específicas dessa parte da aplicação. Uma skill desenhada apenas para back-end não acomoda essa expansão sem acoplamento excessivo, porque sua estrutura já nasce presa a um único tipo de implementação.

### Tarefas fora de fase e rigidez do fluxo
Nem todo trabalho entra em uma fase formal de implementação. Refatorações, ajustes pontuais e outras tarefas esporádicas exigem um processo que aceite variações de escopo sem depender da mesma estrutura rígida do planejamento de fase. Quando a skill é fechada demais, qualquer desvio do fluxo principal exige refatoração da própria automação.

### Workflow modular por etapas
A evolução proposta quebra o processo em partes como contexto, validação, revisão e geração. Cada etapa passa a ter responsabilidade mais clara e pode ser alterada sem obrigar mudanças em todo o restante do fluxo. Esse desacoplamento permite, por exemplo, ajustar apenas a construção de contexto sem quebrar a validação ou a geração posterior.

### Custo agregado versus custo por execução
Granularizar reduz a janela de contexto em cada execução individual, porque cada skill opera sobre um recorte menor do problema. Em compensação, o custo total agregado pode crescer, já que haverá revalidação, consolidação e mais interações entre etapas. Essa troca é aceitável quando o ganho em controle, revisão e precisão supera o aumento de processamento total.

### Reutilização em Greenfield e Brownfield
Como o novo ciclo separa responsabilidades, ele pode ser adaptado tanto para projetos Greenfield quanto para Brownfield sem reescrever toda a automação. A mudança deixa de acontecer em uma skill “casada” com um único cenário e passa a ocorrer em módulos do processo. Isso torna o workflow mais sustentável à medida que o projeto evolui.

### Refinamento progressivo em vez de skill mágica
Não existe uma única skill capaz de resolver todo o desenvolvimento com qualidade e facilidade de manutenção ao mesmo tempo. À medida que responsabilidades se acumulam, a automação pode até continuar produzindo saídas úteis, mas se torna difícil de modificar, revisar e estender. Um processo bem estruturado funciona como um funil de refinamento: várias etapas sucessivas reduzem ambiguidade até chegar a um plano final mais assertivo.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer uma revisão do nosso planejamento de implementação da fase, exatamente da skill de plan phase, que nós usamos para poder desenvolver a fase 1 de configuração do NestJS e também a fase 2 do back-end da autenticação. Nós já tínhamos conversado sobre esse diagrama, entendendo que ele é dividido em algumas etapas, então quando a skill vai rodar, ela tem o seu... contexto, pegando todas as informações pertinentes, o planejamento do projeto, as decisões técnicas, as fases, os guias de criação de testes. Aí ela vai validar, vai pesquisar questões envolvidas com as bibliotecas, vai decompor os Step Implementations e aí define as ações técnicas.

**[00:52]** Ah, vai criar tal arquivo, vai fazer tal configuração. E vai escrever os testes para que isso seja rodado a cada final de Step Implementation, contendo critérios de aceitação e também as especificações técnicas, como modelagem de dados, contrato da API, matriz de autorização, catálogo de erros e os eventos e mensagens, porque nós temos a parte ali de um serviço em background. Tudo isso é consolidado no documento Markdown que nós usamos para fazer o nosso desenvolvimento, ele tem o mapeamento. Tem o que é entregável, enfim. Foi um processo muito bom, nós vimos como deixar que a IA execute tudo sem ficar sendo a babá da IA. Mas quando nós estamos falando agora em front-end e pensando em outras coisas, esse planejamento da fase pode passar por alguns percalços.

**[01:50]** Por exemplo, à medida que o projeto vai aumentando, então eu vou ter várias fases, mais arquivos, e como nós estamos fazendo tudo numa tacada só, esse planejamento pode envolver muita janela de contexto. Claro que nós falamos aqui sobre usar um modelo com inferência mais alta para processar esse planejamento, independente do que seja. Nós vamos ter uma janela de contexto maior para poder fazer essa situação, mas isso aqui pode aumentar de forma desnecessária a janela de contexto.

**[02:41]** Mas também aqui a questão é a granularidade do planejamento. Porque como está sendo feito tudo numa tacada só, nós estamos tendo a oportunidade de fazer a revisão apenas no arquivo final. Eu não consigo fazer revisão... Aqui na parte de validação, não consigo saber o que foi validado, não consigo confrontar novamente essas informações. Nós não temos uma cadência maior. E essa cadência maior, que nós já falamos muito aqui nas aulas, é que vai permitir que você tenha um plano bem feito, que vai executar conforme as suas necessidades. E também, uma vez que nós agora vamos ter a necessidade do front-end, no meio de tudo isso, Obviamente nós teríamos que mudar esse planejamento da fase, que agora ele vai abranger tanto o back-end quanto o front-end, os dois.

**[03:45]** Eu teria que pensar em camadas do front-end para que elas fossem adicionadas. Não daria para usar essa skill da forma que ela está, porque ela está focada apenas para... back-end. Também, se nós precisássemos fazer tarefas esporádicas, como fazer uma refatoração, alguma implementação que não tem nenhuma relação com fase, eu não conseguiria. Então, a nossa skill, ela tem um ambiente muito fechado, muito rígido, que não permite a extensão. E vai ser exatamente esse processo que nós vamos fazer, que nós vamos trabalhar aqui nesse novo ciclo.

**[04:38]** Nós vamos expandir a ideia desse planejamento da fase, permitindo ter um processo mais granular, mais cadenciado, mais orientado a revisões. E aí nós vamos ver exatamente o resultado. Inclusive, como ele vai ser granularizado, nós vamos ter um uso menor... de janela de contexto, quando nós executarmos cada etapa, porque cada etapa vai ser separada, mas no agregado, obviamente, nós vamos utilizar mais janela de contexto, porque nós vamos revalidar, vai ter uma skill para poder consolidar a validação que já foi feita, enfim. Nós vamos basicamente quebrar em contexto, validação, revisão disso e geração, mas... tem um outro universo além.

**[05:31]** Fora que também nós vamos adicionar algumas questões de front-end. O ponto é que um processo como esse vai permitir que você use ele tanto num projeto Greenfield quanto num Brownfield e faça as modificações necessárias sem que você tenha que refatorar totalmente a skill que está toda ali casadinha. Porque nós vamos ter um planejamento do contexto, eu posso mudar o planejamento do contexto apenas e não quebrar a validação, mudar a validação e não quebrar o restante para frente. Mas nesse ponto, conseguir ter um pé no freio para executar todo o contexto que precisa ser construído, que precisa ser implementado.

**[06:24]** Tendo um olhar ainda mais específico, mais apurado do que precisa ser desenvolvido. E tudo isso vai fazer com que o nosso resultado final seja muito mais assertivo de acordo com tudo o que foi feito. Então, isso aqui serve como uma lição já, antes da gente implementar tudo isso, não existe um workflow de desenvolvimento, em que você vai encontrar uma skill apenas, uma skill mágica, que vai resolver todas as suas questões. Porque essa skill vai ser tão sobrecarregada que ela pode até ter um bom trabalho, mas a modificação dela não vai ser muito boa. Então, hoje, qualquer processo de desenvolvimento bem estruturado, ele passa por várias skills, ou por vários comandos, ou por várias etapas, para que...

**[07:19]** a gente tenha esse refinamento, imagina como se fosse um funil. A gente vai refinando, refinando, refinando, refinando, até chegar no resultado final, como se fosse um açúcar ou um arroz. Você foi refinando até chegar ali no grão que foi totalmente remodelado, ou no açúcar que não é o açúcar mascavo, não é o açúcar intermediário, é o açúcar refinado, que é o resultado de todo um processo que aconteceu. Então, eu vou trazer todo esse processo para vocês e fiquem livres para agregá-lo da forma que você quiser no seu projeto ou para poder fazer quaisquer melhorias ou modificações, adaptando para as suas necessidades.

---

← [Introdução ao novo clico de desenvolvimento com IA](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a01-introducao-ao-novo-clico-de-desenvolvimento-com-ia.md) · [Entendendo workflow de desenvolvimento expandido](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a03-entendendo-workflow-de-desenvolvimento-expandido.md) →
