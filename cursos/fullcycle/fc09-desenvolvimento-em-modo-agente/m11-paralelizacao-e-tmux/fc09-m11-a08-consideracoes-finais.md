---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Paralelização e tmux"
aula: 8
titulo: "Considerações finais"
duracao: "05:25"
status: transcrita
conteudo_id: 18053
video_id: "697e3d26-267b-43bf-a5a3-abb050202651"
temas: []
---

# Considerações finais

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Paralelização e tmux](fc09-m11-paralelizacao-e-tmux.md)

← [Resultado da execução](../m11-paralelizacao-e-tmux/fc09-m11-a07-resultado-da-execucao.md)

## Resumo da plataforma

### Harness Engineering além da skill
Harness Engineering não se resume à skill usada para orquestrar agentes. A skill é apenas um mecanismo operacional dentro de um ambiente maior, composto por regras, artefatos, scripts, validações e convenções que mantêm a execução dentro de um comportamento esperado. Esse foco no ambiente importa porque ferramentas específicas podem ser substituídas com o tempo, enquanto a necessidade de estruturar o trabalho do agente continua existindo. O valor duradouro está no sistema que cerca a automação, não no nome da ferramenta atual.

### O harness como conjunto de artefatos e restrições
Retomando os fluxos já vistos com `agents.md`, scripts, avaliação e PRD, o harness ganha consistência quando esses elementos trabalham em conjunto. Arquivo de contrato, especificação, plano e PRD não são documentação acessória: eles delimitam escopo, reduzem ambiguidade e orientam a tomada de decisão do agente. Quanto mais coerentes esses artefatos estiverem entre si, menor a chance de desvio durante a implementação. O harness funciona como uma moldura operacional que transforma intenção de produto em execução controlável.

### Determinismo e gates como mecanismos de contenção
Scripts determinísticos e gates existem para bloquear saídas claramente inadequadas antes que elas se propaguem pelo fluxo. Eles não substituem a capacidade do modelo, mas impõem limites verificáveis para impedir erros grosseiros e forçar correções quando o resultado foge do padrão esperado. Esse controle é especialmente importante em pipelines com agentes, porque a velocidade de execução aumenta o custo de deixar desvios passarem. O harness, nesse ponto, atua como uma camada de contenção e realinhamento.

### Evolução conjunta entre modelo e harness
O harness não é estático, porque os modelos também não são. Quando um modelo melhora, instruções excessivamente rígidas podem deixar de ajudar e passar a limitar decisões que o agente já conseguiria tomar com qualidade. A consequência prática é que skills, planos e regras precisam ser recalibrados periodicamente para equilibrar controle e autonomia. Um harness maduro não é o mais detalhista possível, e sim o que impõe estrutura suficiente sem sufocar a capacidade do modelo.

### Maturidade do projeto com IA
Maturidade, nesse contexto, é o estágio em que regras, convenções e expectativas já estão claras o bastante para reduzir desvios recorrentes. Isso aparece quando o `agents.md` fica mais sólido, o processo se estabiliza e os resultados da IA se tornam mais previsíveis. A confiança não surge por otimismo, mas pela repetição de ciclos em que o sistema produz saídas aceitáveis com menos correções. Buscar maturidade significa transformar experimentação em processo confiável.

### Greenfield versus codebase existente
Em projetos greenfield, o caos inicial é maior porque o harness e os padrões do sistema ainda precisam ser construídos quase do zero. Já em uma codebase existente, mesmo sem um harness maduro, o código costuma carregar convenções, estruturas e decisões anteriores que servem como base para padronização. Isso muda o problema: em vez de inventar tudo, o trabalho passa a ser ler o sistema, identificar padrões úteis e incorporá-los ao harness. Por isso, começar com software já existente pode parecer mais complexo, mas frequentemente oferece mais apoio estrutural para orientar agentes.

### Evolução contínua do processo
A estabilidade do desenvolvimento com agentes depende de revisão contínua, não de configuração definitiva. À medida que o projeto amadurece, o harness precisa ser ajustado para refletir novas capacidades dos modelos, novos padrões da codebase e novos critérios de qualidade. Esse processo incremental reduz erro, aumenta previsibilidade e melhora a relação entre autonomia do agente e governança técnica. O objetivo final é um ambiente em que a IA opere com liberdade suficiente para produzir bem, mas dentro de limites que preservem consistência.

## Transcrição

**[00:01]** Bom, pessoal, indo para as considerações finais aqui desse nosso módulo de Harness Engineering. O ponto principal que eu quero que vocês entendam é que daqui para frente, essas ferramentas que a gente está utilizando, cada vez mais elas vão fazer. Eventualmente, a skill que eu mostrei aqui para vocês, eventualmente, ela não vai ser mais necessária porque ela pode ser substituída por alguma ferramenta ou por algum novo recurso. que os agentes vão ter. Mas o que eu acho mais importante é a gente não focar necessariamente na skill, mas você focar no ambiente em volta que acaba ficando. E é disso que se trata a parte de Harness Engineer.

**[00:47]** Então, a skill é um dos recursos que a gente tem para conseguir gerar esse fluxo e esse processo. Mas lembre-se de que tudo o que a gente fez até agora, o que a gente fez durante esse capítulo, não foi ficar apenas brincando com skill. Nós tivemos mudanças ali no agents.md, nós tivemos scripts para subir e descer o sistema, nós temos caras que vão gerenciar as portas, a gente tem o processo de avaliação. Como que isso é feito? Nós temos o arquivo de contrato, nós temos a especificação, nós temos o arquivo de plano, a gente tem o PRD. Todos esses artefatos que a gente acaba tendo são totalmente, nesse caso, necessários para o meu Harness ficar cada vez mais coerente, mais conciso e conseguindo fazer com que o agente não saia ali do escopo que era para ele trabalhar.

**[01:46]** Lembrando também que nós temos os aspectos determinísticos, ou seja, scripts que vão rodar, os gates que vão ser executados exatamente para garantir que erros mais grotescos ou pontos que estão muito fora do que a gente está imaginando, esses scripts consigam, vamos dizer assim, bloquear e fazer com que a IA reajuste para ela trabalhar dentro do padrão que a gente está querendo trabalhar. Então, a parte de Harness, ela mantém tudo da forma como a gente espera. Vai ser perfeito? Não. A IA e o processo de desenvolvimento, eles vão melhorar conforme o tempo vai passar, certo? O modelo vai mudando, o nosso Harness tem que ir mudando junto, né?

**[02:35]** Cada vez que a gente, sei lá, eu gravo uma aula e, eventualmente, sai um modelo novo entre uma aula e outra, eu de cara consigo perceber... Se alguma coisa mudou, se eu tenho que deixar, por exemplo, as minhas skills, os meus planos mais flexíveis, porque o modelo começa a ficar mais, vamos dizer, inteligente, então eu não preciso dar uma orientação ali extremamente precisa ou detalhada, porque ele já é capaz de tomar decisões que vão fazer com que ele gere um trabalho melhor sem eu limitar a capacidade dele de programar. Então, espero que você tenha curtido essa parte de Harness Engineering. Tem muita coisa que, ao longo do tempo, a gente pode ir evoluindo, você deve evoluir, mas o ponto principal é...

**[03:23]** Uma vez que você começou o seu projeto, você vai perceber que, em algum momento, o seu projeto vai entrar em um momento de maturidade. O que isso significa? Onde as minhas regras já estão mais claras, sei lá, O meu agent.md já está mais, como que eu posso dizer, mais maduro, apesar de ele sempre vai... Apesar de a gente sempre melhorar, mas ele já está mais maduro, O meu projeto tem menos desvios, a IA erra menos. Então, conforme o tempo vai passando, o processo de desenvolvimento vai ficando mais estável e a gente vai confiando cada vez mais no resultado que a IA vai gerando. Então, esse nível de maturidade é o nível que a gente acaba buscando. Se você perceber, quando a gente sai do zero... para criar um novo projeto, algo totalmente Greenfield, o caos é muito maior porque a gente está organizando basicamente aquele harness ali do zero.

**[04:21]** Ou a mesma coisa é um projeto que eu já tenho ali milhares de linhas de código e eu vou começar a trabalhar com a IA ali naquele momento. Então, nesse caso, o que vai acontecer? Eu não tenho um harness maduro, porém eu já tenho um code base que já tem padrões que vão me ajudar a fazer com que esse meu harness seja mais, não só mais flexível, mas a gente ter esse cara com uma possibilidade maior de padronização, uma vez que a gente já tem um codebase. Então isso é muito mais poderoso. Da forma como a gente fez aqui, a gente sai de um caos gigante, porque a gente não tem absolutamente nada. Quando a gente já tem um projeto, às vezes pode parecer que é mais complexo, mas na realidade já existe o padrão, é muito mais em relação à parte de varrer código, entender o que está acontecendo e ir evoluindo esse harness de forma geral, tá?

**[05:16]** Mas espero que você tenha gostado desse capítulo e é isso aí, galera. Abraço aí pra vocês.

---

← [Resultado da execução](../m11-paralelizacao-e-tmux/fc09-m11-a07-resultado-da-execucao.md)
