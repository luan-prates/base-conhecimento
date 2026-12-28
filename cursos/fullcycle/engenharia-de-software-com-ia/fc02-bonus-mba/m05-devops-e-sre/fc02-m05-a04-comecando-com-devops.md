---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Devops e SRE"
aula: 4
titulo: "Começando com DevOps"
duracao: "11:04"
status: transcrita
conteudo_id: 15403
video_id: "00aee3c9-f5c5-4526-8956-00190e492029"
temas: []
---

# Começando com DevOps

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Devops e SRE](fc02-m05-devops-e-sre.md)

← [Resolução](../m05-devops-e-sre/fc02-m05-a03-resolucao.md) · [Cargo e evolução](../m05-devops-e-sre/fc02-m05-a05-cargo-e-evolucao.md) →

## Resumo da plataforma

### Cultura DevOps como redução de atrito
DevOps, já definido anteriormente, ganha forma concreta quando desenvolvimento e operação deixam de atuar como fronteiras rígidas e passam a operar como partes do mesmo fluxo. Isso exige colaboração contínua, não apenas repasse de tarefas entre áreas. O objetivo prático é reduzir fricção para que mudança e estabilidade coexistam com menos conflito. Quando cada lado entende minimamente o trabalho do outro, decisões técnicas passam a considerar o impacto real em produção.

### Conhecimento cruzado entre desenvolvimento e operação
Conhecimento cruzado não significa transformar todo desenvolvedor em especialista de infraestrutura nem toda pessoa de operação em engenheira de software completa. Significa criar base suficiente para que desenvolvimento entenda ambiente, rede e execução, enquanto operação compreende o básico do código, do build e do comportamento da aplicação. Esse entendimento reduz diagnósticos cegos e melhora a qualidade das decisões antes do deploy. O efeito mais importante é diminuir dependência de repasses entre áreas para resolver problemas previsíveis.

### Tooling como materialização da cultura
Tooling é o conjunto de ferramentas, processos e automações que transforma colaboração em fluxo executável. Sem esse ferramental, a cultura fica restrita à intenção, porque o trabalho continua manual, fragmentado e sujeito a erro. Pipelines, automações de build, validações e rotinas operacionais compartilhadas são exemplos de como a integração entre áreas vira prática repetível. O ponto central não é a ferramenta específica, mas o fato de ela incorporar acordos técnicos entre desenvolvimento e operação.

### Awareness de produção
Awareness de produção é a capacidade de desenvolver com consciência do ambiente real onde o software será executado. Isso inclui entender dependências externas, comunicação entre sistemas, restrições de rede, consumo de recursos e características do runtime. Esse awareness existe para evitar que o software seja validado em um contexto artificial e falhe quando encontra as condições reais de produção. Retomando o problema de incidentes e entregas frequentes, essa consciência desloca parte da prevenção para antes da publicação.

### Proximidade entre ambientes
Ambientes próximos de produção reduzem variabilidade entre o que foi testado e o que será executado em operação. O exemplo com containers ilustra isso: quando o desenvolvimento ocorre em um contexto mais parecido com o ambiente final, a chance de incompatibilidades cai. Essa proximidade obriga o time a entender melhor estrutura, rede e comunicação entre componentes, porque essas diferenças deixam de ser invisíveis. O ganho não é apenas técnico; ele reduz o argumento defensivo de que algo “funcionava antes do deploy”.

### Testes automatizados como mitigação de risco
A área de testes pode continuar existindo, mas o fluxo muda quando o desenvolvedor assume testes automatizados como parte da entrega. Esses testes cobrem operações principais antes da entrada em produção e reduzem a chance de regressões passarem adiante. Retomando o cenário de entrega frequente, isso é o que torna o volume de mudanças operacionalmente viável sem depender de validação manual a cada publicação. O valor dos testes está em mitigar problemas cedo e padronizar verificações críticas.

### CI/CD como fluxo separado e integrado
CI/CD, já referenciado anteriormente, aparece aqui como a esteira que absorve build, testes e release de forma integrada e testável. A mudança importante não é a sigla em si, mas o deslocamento dessas etapas para um processo automatizado e contínuo, em vez de uma passagem manual entre áreas. Quando o desenvolvedor sobe uma mudança, a esteira executa validações e prepara a publicação com previsibilidade maior. Esse fluxo depende diretamente de tooling compartilhado e de critérios técnicos acordados entre quem desenvolve e quem opera.

### Monitoramento reativo versus observação do sistema
Monitoramento é reativo: ele avisa que algo saiu do esperado por meio de alarmes e alertas. Isso é necessário, mas insuficiente, porque detectar a falha não explica sua causa. Observar o sistema significa reunir sinais que permitam entender por que o comportamento degradou, acelerando o tempo de recuperação. A diferença prática é sair de “algo quebrou” para “qual interação, recurso ou componente provocou a falha”.

### Responsabilidade compartilhada sobre logs, tracing e métricas
Observabilidade só funciona quando logs, tracing e métricas nascem junto com o software, e não como adaptação posterior feita apenas por operação. O desenvolvedor precisa instrumentar a aplicação de modo que o comportamento interno fique visível, enquanto operação precisa coletar, correlacionar e usar esses sinais no ambiente real. CPU, memória, comunicação entre serviços e eventos da aplicação passam a compor a mesma investigação. Se esses insumos não forem planejados desde a construção, observar o sistema em produção se torna limitado ou até inviável.

### Evolução do fluxo para uma cultura operacional integrada
Retomando o cenário de incidentes em silos, a reorganização do fluxo acontece quando pipeline, testes, ambientes próximos e sinais observáveis passam a fazer parte da entrega normal. Desenvolvimento deixa de entregar apenas código; passa a entregar software testável, implantável e investigável. Operação deixa de atuar apenas depois da falha; participa da definição de como o sistema será publicado, monitorado e entendido em produção. Essa integração é a base que depois permite especialização maior e a transição para papéis mais estruturados, como SRE.

## Transcrição

**[00:00]** Bom, pessoal, como eu falei para vocês, chegava num momento que isso aqui era insustentável. Então, o que a gente começou a ter a partir de um momento? Deixa eu até traçar uma linha aqui, só para deixar bem claro que o panorama nesse momento mudou. E aí a gente chegou nessa parte de cultura DevOps. Primeira coisa, por que a gente tem esse nome DevOps? Basicamente, é juntar o dev e operação. Para que esses caras pudessem trabalhar em conjunto. E para isso, o que a gente tem aqui? A gente precisa um.

**[00:46]** Tá? A gente precisa de que o desenvolvedor entenda o mínimo de infra operação e etc. Ok? E do lado do desenvolvedor, não sei nem por que eu pintei a corzinha aqui, mas eu preciso que o cara de infra tenha o básico de desenvolvimento. Porque no final das contas, nesse momento a gente cai numa necessidade muito grande, que é o quê?

**[01:42]** Tooling. Então quando a gente está falando em DevOps ou SRE ou qualquer coisa desse tipo, a gente está falando desses caras trabalharem em conjunto o tempo inteiro. Ou seja, que a empresa realmente tivesse uma cultura de fazer um processo de melhoria contínua pra que esse ciclo ele acontecesse mais rapidamente. Ok? E quando esses caras, eles conseguem trabalhar junto, ou seja, a área de dev e a área de operação, a gente diminui toda essa fricção. Né? E quando a gente diminui essa fricção, a gente tem a possibilidade de melhorar muito mais os processos, se todo mundo entender um pouco de tudo.

**[02:32]** E aí a gente precisa de algo no final das contas que é chamada de tooling. E o que que é tooling no final das contas? É ter ferramentas, processos, automações para que tudo isso aconteça de forma mais fluida então, no final das contas o que que acontece? quando eu chego nesse momento de dev, qa e etc tudo isso existe até hoje, normalmente a área de qa existe mas build e release monitorar e tudo isso, eles acabam fazendo parte de um ciclo muito grande. Por quê? Porque aqui o desenvolvedor já vai começar a trabalhar com práticas, ou normalmente a gente chama isso de awareness com mais conhecimento do ambiente de produção até a gente chegar em momentos onde nós chegamos com containers por exemplo, eu estou dando um exemplo de containers, se eu desenvolvo muito próximo ao ambiente em que esse software vai pro ar a chance de dar problema é muito menor mas quando isso começa a acontecer eu obrigatoriamente, eu tenho que conseguir entender melhor sobre esses ambientes, um pouco melhor sobre a estrutura, a parte de rede, a parte de comunicação entre um sistema e outro.

**[04:14]** Então eu preciso e sou forçado a deixar esse ambiente o mais próximo possível de produção. E se isso acontece, naturalmente essa parte aqui ela vai funcionar um pouco melhor. A área de testes, ela sempre existiu e ainda sempre, e ela ainda existe em muitas empresas. Mas o desenvolvedor aqui nesse momento, ele é obrigado também a testar de forma automatizada. Por quê? Porque se eu testo isso de forma automatizada, as principais operações, eu tenho menos risco de ter problemas em produção. Certo? Menos risco. Agora, o grande ponto é que quando eu testo de forma automatizada, grande parte dos problemas que eu acabo tendo aqui, eles já são resolvidos por padrão.

**[05:11]** O que eu preciso garantir é que antes desse cara entrar em produção, esses testes e tudo que acontece aqui, eles acabam sendo mitigados pra caramba. Então, esse aí é o grande ponto da situação. Bacana? Então, uma vez que isso começa a acontecer, essa área que normalmente ficava fazendo o build e o release, o que que acontecia? Esses processos, eu vou tirar acontecia? Ela, esses processos, tá? Eu vou tirar o QA daqui, tá, pessoal? Mas eu não tô querendo dizer que essa etapa aqui não possa ter QA, tá? O que eu tô querendo dizer aqui é que nessa etapa aqui, a gente começa a ter um processo um pouco separado, tá? E qual que é esse processo separado nesse momento?

**[06:10]** Esse processo se chama de CI e CD. Ou seja, deploy, integração contínua, e deploy contínua, né? Acredito que você já trabalhe nesse formato nos dias de hoje, já entenda direito como é que funciona uma esteira de CA e CD, mas na real, quando o desenvolvedor sobe alguma coisa, aqui a gente testa, a gente faz o build, a gente conseguea, a gente faz o build, a gente consegue fazer o release de forma integrada testável, e pra isso aqui nesse momento, novamente a gente cai nessa situação, eu tenho tooling, ou seja, eu tenho um ferramental que me ajuda a chegar exatamente aqui nessa situação, tá? Ou seja, eu tenho exatamente caras que são desenvolvidos, feitos por desenvolvedor, que são entendidos pela área de operação, que a área de operação também desenvolve em conjunto, ou só ela, porque ela também entende um pouco de desenvolvimento.

**[07:29]** Então, quando a gente acaba caindo nesses aspectos, as coisas começam a funcionar melhor. E aí, a gente vai para uma outra parte, que é a parte de monitorar. Mas naquela época, o que acontecia? Monitorar é soar alarme. Por que eu estou dizendo isso? Porque monitorar é, na realidade, algo reativo. O que é algo reativo? Você espera um problema acontecer, quando acontece, alguém te avisa, que nesse caso é a área de monitoramento, o monitor, os alertas, e daí você toma alguma ação. E, então, o que acontece?

**[08:16]** Atualmente, a gente adicionou um cara aqui, que é monitorar e observar. O que isso significa? O monitoramento é quando eu fico esperando algo acontecer. O observar é entender o porquê realmente isso aconteceu. Porque daí esse tempo aqui de recuperação vai ser muito melhor. esse tempo aqui de recuperação vai ser muito melhor. E para que isso aconteça, o desenvolvedor também tem que conseguir, nesse caso, entender o que está acontecendo com o sistema. Então, o desenvolvedor, nesse momento, tem que entender mais de servidor, ele tem que entender de utilização de logs, ele tem que entender mais de servidor, ele tem que entender de utilização de logs, ele tem que entender a parte de comunicação, tracing, ele tem que conseguir olhar no final das contas tudo o que está acontecendo no sistema que possa afetar a aplicação.

**[09:19]** Inclusive, métricas de um servidor. Como que está a CPU, como que está a memória, às vezes o sistema mudou, começou a exigir mais recurso computacional. Então, nesse momento, tanto a área de operação precisa monitorar e observar, quanto o desenvolvedor precisa monitorar e observar. E para que isso aconteça, esse cara aqui tem que nascer aqui dentro. Essa parte aqui tem que nascer obrigatoriamente aqui dentro. Se ela não nasce aqui dentro, o que isso acontece no final das contas? É se observar acaba se tornando impossível.

**[10:05]** E ele acaba se tornando impossível por um único caso, um único sentido. É porque eu não tenho, no final das contas, condição de fazer com que eu tenha insumos o suficiente para eu fazer esse observar, que hoje a gente chama de observabilidade. Então, quando a gente cai nesse momento, a gente acaba gerando essa cultura de integração, ou seja, o desenvolvedor e a operação, eles trabalhando em conjuntos de uma forma muito mais harmoniosa e processual, onde uma área entende um pouco melhor da outra, fazendo com que o fluxo de trabalho acabe trabalhando em conjunto.

**[10:51]** Legal? Então é gerada essa cultura. O grande ponto é que, num momento, isso acaba virando um cargo também. A gente vai falar isso em seguida e depois a gente vai entrar na área de SRE, tá bom? Vamos nessa.

---

← [Resolução](../m05-devops-e-sre/fc02-m05-a03-resolucao.md) · [Cargo e evolução](../m05-devops-e-sre/fc02-m05-a05-cargo-e-evolucao.md) →
