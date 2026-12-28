---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 5
titulo: "Guardrails e enforcements mecânicos"
duracao: "04:35"
status: transcrita
conteudo_id: 17889
video_id: "5d41c73c-20b6-4e92-bcd6-e44ff265b29b"
temas: []
---

# Guardrails e enforcements mecânicos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Unidades pequenas e verificaveis](../m06-principios-de-harness-engeering/fc09-m06-a04-unidades-pequenas-e-verificaveis.md) · [Evaluation](../m06-principios-de-harness-engeering/fc09-m06-a06-evaluation.md) →

## Resumo da plataforma

### Guardrails e constraints como reforço estrutural
Guardrails e constraints são mecanismos usados para reforçar como o sistema deve evoluir durante a execução de agentes. Eles existem porque, mesmo com uma arquitetura bem definida, a geração contínua de código tende a introduzir desvios graduais de padrão, dependência e organização. Em Harness Engineering, isso complementa o ambiente e os artefatos já definidos: em vez de apenas orientar o agente, você também restringe mecanicamente o espaço de erro.

### Desvios arquiteturais que surgem durante o desenvolvimento
Uma arquitetura em camadas embute regras implícitas de dependência. Se a UI pode consumir um service, mas o service não pode depender da UI, então essa direção de importação já é uma constraint verificável. O mesmo vale para configurações acessíveis por várias camadas e para types que não devem depender de nada; quando essas regras não são fiscalizadas, a IA pode degradar a arquitetura aos poucos sem perceber.

### Linters customizados como enforcement mecânico
Linters customizados são programas que analisam o código gerado para detectar violações objetivas, como quebra de hierarquia entre camadas. Retomando aquela arquitetura com config, repositório, service, runtime e UI, o linter transforma essas convenções em verificações executáveis. Quando encontra uma violação, ele não precisa interpretar intenção: apenas sinaliza que a regra foi quebrada.

### Validação determinística versus validação probabilística
Nem toda checagem precisa passar por um modelo. Quando a regra é binária — permitido ou proibido — uma validação determinística é mais barata, mais rápida e mais confiável do que pedir julgamento probabilístico à IA. Isso reduz consumo de tokens e aumenta a previsibilidade do harness, porque certas decisões deixam de depender da interpretação do modelo.

### Execução automática no fluxo do agente
O enforcement mecânico produz resultado quando é acoplado ao fluxo de trabalho. Essas verificações podem rodar antes de um commit, ao final de uma tarefa declarada como concluída ou em hooks que forcem a execução sempre que o agente tentar avançar. A regra deixa de ser uma recomendação textual e passa a ser uma condição operacional para continuar.

### Regras binárias de arquitetura
Algumas restrições são adequadas para automação justamente porque não admitem ambiguidade. Se o controller não pode conter regra de negócio, ou se ele não pode chamar o repositório diretamente, isso pode ser expresso como uma política verificável por script. Nesse caso, o guardrail não “aconselha” o agente: ele impede ou denuncia uma violação concreta.

### Guardrails além do prompt
Prompting continua útil, mas não deve ser o único mecanismo de controle. Quando um erro recorrente da IA pode ser detectado por script, a melhor resposta costuma ser transformar esse erro em uma checagem automática. Quanto mais partes críticas do sistema forem protegidas por regras determinísticas, mais claro fica que o agente está sendo guiado por um ambiente bem especificado, e não apenas por instruções textuais.

## Transcrição

**[00:00]** Bom, pessoal, e agora a gente entra numa parte que é uma das partes que eu acho mais importantes, inclusive, sobre Harness Engineering, que é quando a gente está falando de Guardrails e Constraints. Ou seja, são pontos onde a gente consegue reforçar como que a gente quer que o nosso sistema funcione. E o porquê que eu estou dizendo isso? Novamente, a gente já comentou, conforme o software vai sendo desenvolvido, a gente, aos poucos, a gente vai tendo desvios. A IA pode começar aos pouquinhos e mudando a forma, o padrão, a arquitetura da sua aplicação e etc. Então, o que acontece? Muitas vezes, a gente tem uma arquitetura clara do nosso sistema.

**[00:47]** Ah, eu tenho o tipo, eu tenho a parte de configuração, eu tenho o repositório, que daí tem o service, que vai para um runtime, que depois vai para uma UI. Se eu tenho esse padrão, eu tenho algumas coisas claras ali. Por exemplo, a minha UI jamais pode importar um service diretamente. Quer dizer, ela pode importar um service, mas o service não pode importar a UI. Uma config pode ser lida por qualquer camada. Um type não depende de nada. Se você perceber, no nosso software existem padrões. Uma vez que você entende esses padrões, você pode fazer algumas coisas e isso aí é super importante. A primeira coisa que eu recomendo que você faça é criar linters customizados. O que significa?

**[01:34]** Você pode fazer um programa que, e a gente vai ver isso inclusive, que vai rodar em cima de todo o código que foi gerado e vai verificar se existe alguma quebra de hierarquia, por exemplo. Se houver essa quebra de hierarquia, esse linter pode simplesmente avisar o... o próprio agente falando, olha, você quebrou aqui, isso aqui não deveria estar sendo feito dessa forma. Então, esse tipo de coisa é super importante. E o mais interessante é que esses tipos de linter, por exemplo, ou ferramentas e etc., você não precisa usar IA para validar. Pode ser algo realmente determinístico, sim ou não. Ou seja... É um software que roda, toda vez antes de dar um commit, ou toda vez que a IA fala que ela terminou uma tarefa, simplesmente você força ela a executar, você bota um hook, você faz alguma coisa para que aquele software seja executado.

**[02:36]** Quando isso acontece, você consegue garantir consistência no seu sistema e você vai evitar esses tipos de desvio. Então pense nesse caso ali, como que eu consigo fazer um enforcement mecânico? Entendeu? E não necessariamente apenas de forma probabilística. Muita gente com IA utiliza muito o modelo para fazer essas análises e não tem nada de errado. Mas existem algumas coisas que podem ser preto no branco dentro da sua aplicação que vai fazer você economizar token, vai ser mais rápido e você vai garantindo e tendo cada vez mais certeza que algumas regras que você consegue, que você quer, elas sejam cumpridas ali ao pé da letra. Ou seja, você não tem ambiguidade, é regra binária. Então, Não tem como você colocar uma regra de negócio no seu controller ou fazer o seu controller chamar o seu repositório diretamente.

**[03:34]** Não, você pode fazer softwares ali que façam essas validações. Então, esses guardrails, essas constraints, elas vão permitir com que você evite... alguns desvios que às vezes eles são os desvios grosseiros e a gente acaba deixando passar. Então o linter é apenas uma das coisas que você pode fazer. Agora pense hoje no seu sistema o que você acha que a IA está fazendo de errado e que você pode melhorar. Mas essa melhora não é apenas no prompt. É em, sei lá, que script você pode fazer que consegue validar. Se a IA não fez besteira em determinada parte do seu software. Então, quanto mais determinístico você for eventualmente, mais claro vai ser se você está fazendo com que o agente seja guiado por você da melhor forma possível. Fechou?

---

← [Unidades pequenas e verificaveis](../m06-principios-de-harness-engeering/fc09-m06-a04-unidades-pequenas-e-verificaveis.md) · [Evaluation](../m06-principios-de-harness-engeering/fc09-m06-a06-evaluation.md) →
