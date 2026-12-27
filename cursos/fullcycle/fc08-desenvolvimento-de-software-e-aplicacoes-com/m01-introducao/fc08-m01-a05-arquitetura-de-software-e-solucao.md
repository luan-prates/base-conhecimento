---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Introdução"
aula: 5
titulo: "Arquitetura de Software e solução"
duracao: "06:13"
status: transcrita
conteudo_id: 17381
video_id: "a8d821da-671a-4fbe-ae40-ed6263cd4bb2"
temas: []
---

# Arquitetura de Software e solução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Introdução](fc08-m01-introducao.md)

← [Documentação e artefatos](../m01-introducao/fc08-m01-a04-documentacao-e-artefatos.md) · [Spec Driven Development](../m01-introducao/fc08-m01-a06-spec-driven-development.md) →

## Resumo da plataforma

### Democratização da implementação e limite do software gerado por IA
Ferramentas de geração de software reduziram drasticamente a barreira de entrada para construir protótipos, MVPs e aplicações pequenas. Isso desloca o software comum para áreas de produto e para perfis não especializados, porque o custo de experimentar caiu muito e a velocidade inicial aumentou. O exemplo da pessoa sem conhecimento de HTML que consegue montar um sistema com área administrativa mostra exatamente essa mudança: a implementação básica foi democratizada, mas os problemas de segurança e qualidade continuam existindo. O valor técnico deixa de estar em “conseguir gerar algo” e passa a estar em garantir que esse algo possa operar com confiabilidade.

### Software crítico exige profissional especializado
Nem todo software tolera código frágil, arquitetura improvisada ou integração mal resolvida. Sistemas críticos precisam escalar, lidar com regras complexas, conversar com outros ecossistemas e manter segurança operacional, o que exige decisão técnica consciente e não apenas geração automática de código. A diferença central não é entre “quem programa” e “quem não programa”, mas entre quem produz um protótipo funcional e quem consegue transformar esse protótipo em solução real. É nesse ponto que o profissional especializado continua indispensável.

### O desenvolvedor como arquiteto de software e de solução
O papel do desenvolvedor se desloca da execução manual para a definição estrutural do sistema. Em vez de concentrar valor em criar arquivos e implementar tudo diretamente, o profissional passa a responder por arquitetura, boas práticas, integrações, restrições de produto e coerência entre partes do sistema. Em empresas maiores ou em contextos mais complexos, isso evolui de arquitetura de software para arquitetura de solução, porque a responsabilidade inclui o encaixe do sistema dentro de processos, plataformas e dependências externas. O centro do trabalho deixa de ser o código isolado e passa a ser a decisão técnica que organiza o todo.

### Coautoria de código em vez de autoria solitária
Coautor de código é o profissional que trabalha com a IA como executora da implementação, mas mantém responsabilidade sobre direção, revisão e qualidade do resultado. A IA produz partes do sistema, acelera entregas e reduz trabalho mecânico, enquanto o desenvolvedor define o problema, estabelece critérios e valida consequências técnicas. Isso muda a competência principal exigida: menos digitação manual e mais julgamento, comunicação e capacidade de orientar a construção. A implementação continua existindo, mas deixa de ser a única forma de contribuição relevante.

### Novos eixos arquiteturais trazidos por IA
Retomando o cenário em que protótipos já podem ser gerados rapidamente, a camada seguinte do problema é arquitetural: disponibilidade, segurança, uso de tokens, integrações com aplicações de IA e comportamento operacional do sistema. Esses fatores não eram centrais em muitos softwares tradicionais e agora entram como restrições de primeira ordem. Projetar uma solução com IA significa decidir não apenas “o que o sistema faz”, mas também “quanto custa operar”, “como ele responde sob carga” e “quais riscos novos ele introduz”. A arquitetura passa a absorver variáveis que antes não existiam no mesmo nível.

### Prompt Injection como problema arquitetural
Prompt Injection não é apenas um detalhe de prompt engineering; é uma superfície de ataque que afeta o desenho da solução. Quando um sistema consome instruções, documentos ou entradas externas que podem influenciar o comportamento do modelo, a arquitetura precisa prever isolamento de contexto, validação de entrada, delimitação de permissões e contenção de efeitos colaterais. Isso importa porque um agente com acesso a ferramentas ou dados sensíveis pode executar ações indevidas a partir de contexto malicioso. Tratar esse risco como problema de arquitetura evita que segurança fique dependente apenas de “prompts melhores”.

### Latência de LLM como restrição de projeto
Um LLM pode levar muitos segundos ou até cerca de um minuto para retornar uma resposta completa, e isso altera decisões de UX, backend e integração. Um fluxo síncrono simples pode se tornar inviável quando o usuário espera resposta imediata ou quando outras partes do sistema dependem desse retorno para continuar. A solução pode exigir processamento assíncrono, filas, streaming, estados intermediários e desenho explícito de timeout e retry. Latência, nesse contexto, deixa de ser detalhe de infraestrutura e vira restrição arquitetural.

### Comunicação e resolução de problemas ganham centralidade
Como a implementação tende a ser cada vez mais delegada, o profissional agrega valor ao traduzir problemas de negócio em decisões técnicas executáveis. Isso exige comunicação forte com produto, alinhamento com outras pessoas e capacidade de formular restrições com clareza — algo que se conecta diretamente à documentação como fonte da verdade já estabelecida anteriormente. Sem essa clareza, a IA apenas acelera ambiguidades e amplia erros em escala. Resolver o problema certo passa a ser mais importante do que escrever pessoalmente cada linha da solução.

## Transcrição

**[00:01]** E aqui há um ponto que eu falo bastante, eu acredito que você já deva ter ouvido eu falar, mas o ponto é o seguinte, todo desenvolvedor daqui pra frente vai ter que ser um arquiteto de software e, dependendo do que ele faz na empresa, do tamanho da empresa dele, ele vai ter que ser um arquiteto de solução. Não tem como fugir, galera. O desenvolvedor que a gente conhecia, que programa, acabou. Simplesmente isso acabou. Da forma como a gente conhecia, que ia lá, novo arquivo, etc, esse cara acabou. Ou seja, desenvolver software hoje em dia cada vez mais vai ser parecido com um Wix da vida, lembra? Que faz site automático e tudo mais. Hoje, tá? Qualquer pessoa já tem condição de desenvolver software, tá? Pergunta para a minha esposa. Eu dei o cursor na mão dela, ela não sabe o que significa HTML e ela fez um software para competição de livros entre famílias e etc., com área administrativa e tudo mais, usando o cursor sem programar uma linha.

**[01:06]** É óbvio que tinha um monte de problema de segurança, é óbvio que saiu um monte de código lixo, é óbvio de tudo isso, tá? Mas o que eu estou dizendo é que uma pessoa que nunca viu uma linha de código conseguiu desenvolver isso num cursor da vida, tá? O que eu estou querendo dizer é que se a minha esposa hoje é capaz de fazer isso, daqui um ano, daqui dois anos, daqui três anos, Assim, essas coisas, o software comum que a gente está acostumado, o software da padaria, os softwares pequenos, esses softwares, com certeza, daqui pra frente, eles vão começar, cada vez mais, a serem desenvolvidos por áreas de produto, principalmente as provas de conceito, os MVPs, porque é muito caro mandar para um desenvolvedor fazer um software, sendo que, se você já tem uma ferramenta, e essa ferramenta vai lá, faz o software para você, nem que ele não esteja rápido, ele não esteja eficiente, nem que ele não esteja bonito ou nem que ele não esteja 100% seguro, mas aquilo já saiu um protótipo, já saiu coisas que, se nós desenvolvedores, alguns anos atrás, a gente ia demorar semanas para fazer. Então, o que eu posso dizer é que, no final das contas, todo mundo vai ser um desenvolvedor de software daqui para frente.

**[02:29]** Agora, nem todo mundo vai conseguir desenvolver software crítico, softwares que têm que escalar, softwares que resolvem problemas complexos e que se integram com outros ecossistemas. Eles vão precisar, obviamente, ser feitos por profissionais. E é por isso que eu acredito que você está aqui, inclusive, assistindo essa aula, tá? Então, É uma questão de autoaceitação, tá? Daqui pra frente, todo mundo vai poder ser programador, tá? Agora, a diferença é qual é o tipo de programador. E eu acredito que você já deve saber o tipo de programador que você quer ser. Com certeza, não vai ser um programador de Lovable ou de outras ferramentas, um programador de UX. Você vai querer desenvolver grandes aplicações, em grandes empresas, em grandes ecossistemas. E, para isso, você não tem que, necessariamente, apenas pensar mais em código. Você vai ter que pensar em boas práticas, em arquitetura, em integrações, em produto. A sua parte de comunicação vai ter que ser muito boa. A sua parte de interação com outras pessoas vai ter que ser muito boa.

**[03:36]** porque a gente mais vai resolver problemas agora do que necessariamente implementar a resolução desses problemas, fechou? Porque isso aí já vai estar ali para os nossos modelos de inteligência artificial e as ferramentas para elas fazerem isso para a gente, tá? Então, uma coisa que é claro também é que nós desenvolvedores, a gente vai ter que reaprender muito, mas muito mesmo, na área de arquitetura da IA. Porque o grande ponto é, sim, essa disciplina, o nosso foco é a gente conseguir fazer o desenvolvimento com IA, ou seja, realmente ser mais produtivo, workflows, paralelização, fazer uma pancada de coisa, tá? Mas, a gente tem tipos de softwares novos que estão saindo aí. A gente tem agentes de A que a gente tem que desenvolver. Nós temos integrações de aplicações entre A. A gente tem disponibilidade, segurança, utilização de tokens, a gente tem Prompt Injection, um monte de coisas que a gente não tinha antes. Então, esse tipo de coisa a gente tem que aprender.

**[04:42]** Aquele software normal de todo dia que é crude, isso aí acabou, não vai mais cair no nosso colo, entendeu? E se estiver caindo, vai ser por pouco tempo. Esses tipos de problemas já vão estar resolvidos com o IA. Agora, os grandes problemas são ali que vão exigir da gente. E tem muita coisa mudando e tem muita coisa nova acontecendo. Tecnologias e problemas que não existiam antes, Existem agora. Antes, a gente não tinha problema de ter que aguardar um minuto para receber uma requisição. Dependendo do LLM que você chamar, ele pode demorar um minuto para mandar todos os dados para você. E aí, como é que você vai trabalhar? Então, essa parte de arquitetura é muito importante. Então, eu quero, desde o início, apesar de a gente estar aqui falando em desenvolvimento de aplicações com IA, o que eu quero deixar claramente aqui é que você você deixa de ser um desenvolvedor, você vai ser um co-autor de código e você vai ser a pessoa que vai ajudar a arquitetar toda essa parada, tá? Porque o desenvolvedor que você era antes, você não é mais. Pelo menos, por pouco tempo, Toda essa parada está mudando e não interessa quando eu estou gravando esse vídeo. Daqui pra frente, as coisas só vão mudar e mudar de forma muito forte, acelerada e, novamente, todo mundo vai poder ser um desenvolvedor. Todo mundo já vai desenvolver software. A diferença é qual é o tipo de software e aonde você quer se posicionar. Fechou? Então, vamos nessa!

---

← [Documentação e artefatos](../m01-introducao/fc08-m01-a04-documentacao-e-artefatos.md) · [Spec Driven Development](../m01-introducao/fc08-m01-a06-spec-driven-development.md) →
