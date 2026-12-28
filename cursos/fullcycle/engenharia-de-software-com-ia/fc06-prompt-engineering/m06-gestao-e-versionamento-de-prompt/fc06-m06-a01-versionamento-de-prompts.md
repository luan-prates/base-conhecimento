---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 1
titulo: "Versionamento de prompts"
duracao: "01:46"
status: transcrita
conteudo_id: 16714
video_id: "c61fb266-3128-4c1f-ba15-fce2b43a9ea2"
temas: []
---

# Versionamento de prompts

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Role Specification como Orquestrador](../m05-prompt-para-execucao-de-agentes/fc06-m05-a11-role-specification-como-orquestrador.md) · [Prompts para produtividade em equipe](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a02-prompts-para-produtividade-em-equipe.md) →

## Resumo da plataforma

### Prompt como parte do comportamento do sistema
Prompt não é apenas texto de entrada para um modelo; em aplicações com IA, ele participa diretamente da lógica que define a saída entregue ao usuário. Alterar um prompt pode mudar tom, formato, critérios de decisão, nível de detalhe e até restrições operacionais da resposta, o que equivale a alterar comportamento funcional do produto. Por isso, tratar prompt como artefato descartável cria um ponto cego de engenharia: o sistema muda, mas a mudança não fica governada com o mesmo rigor do código.

### Por que versionamento de prompt é necessário
Versionar prompts significa registrar e controlar mudanças em um elemento que afeta o comportamento da aplicação. Isso existe para que seja possível saber o que mudou, quando mudou e qual efeito aquela alteração produziu no sistema, reduzindo regressões comportamentais e perda de previsibilidade. Se uma resposta piora após uma edição de prompt, a ausência de histórico torna o diagnóstico muito mais difícil, porque o comportamento mudou sem rastreabilidade adequada.

### Prompts de produtividade
Prompts de produtividade são aqueles usados pelo desenvolvedor para acelerar tarefas do dia a dia, como gerar rascunhos, revisar código ou estruturar ideias. Eles importam, mas seu impacto costuma ficar restrito ao fluxo individual ou da equipe, e não ao comportamento final de um produto em produção. Por isso, a gestão desses prompts pode ser mais flexível, já que o risco operacional normalmente é menor.

### Prompts de aplicação
Prompts de aplicação são os prompts incorporados a sistemas que dependem deles para funcionar corretamente. Nesse caso, o prompt deixa de ser apoio à produtividade e passa a compor o comportamento entregue pelo software, o que o aproxima de uma regra de negócio ou de uma decisão funcional do sistema. Quando esse prompt muda, o produto muda junto; por isso, sua gestão exige controle de mudanças, histórico e critérios mais rigorosos de evolução.

### Duas perspectivas de versionamento
Embora ambos sejam prompts, prompts de produtividade e prompts de aplicação não devem ser tratados com a mesma estratégia de versionamento. A diferença central não está no formato do texto, mas na função que ele exerce: apoio ao trabalho do desenvolvedor ou definição do comportamento de uma aplicação com IA. Essa distinção orienta toda a governança posterior, porque o nível de criticidade, rastreabilidade e controle depende do papel do prompt no sistema.

### Foco da governança em projetos com IA
Em projetos que precisam de prompts para funcionar, a gestão de mudanças deixa de ser opcional e passa a ser parte da disciplina de engenharia de software. O objetivo não é apenas guardar versões, mas garantir que mudanças em prompts possam ser entendidas, auditadas e evoluídas com segurança. É nesse contexto que versionamento deixa de ser conveniência e passa a ser mecanismo de confiabilidade do produto.

## Transcrição

**[00:01]** Bom, pessoal, agora a gente chegou num momento interessante aqui dessa nossa disciplina, porque a gente vai falar sobre versionamento de prompts, tá? E, na minha opinião, isso aí é algo muito, vamos dizer assim, subestimado, porque, ao longo do tempo, você vai perceber que o prompt é tão importante quanto o seu código, porque, no final das contas, ele é o que vai mandar o comportamento no comportamento da sua aplicação e tudo mais. Agora, o ponto importante que a gente tem que ficar ligado é que, quando a gente fala em inversionamento de prompts, principalmente para quem é desenvolvedor, a gente pode estar pensando em duas perspectivas. Uma perspectiva é quando você, desenvolvedor, utiliza prompts para a sua produtividade, ou quando você é desenvolvedor, você está em um projeto que integra inteligência artificial e esse projeto utiliza prompts também, e esses prompts precisam ser versionados. Então, apesar de tudo ser prompt, a utilização e o objetivo por trás desses prompts mudam completamente a forma de como você pode fazer o versionamento, tá? Então, nesse capítulo aqui, a gente vai focar bastante nessa pegada de versionamento e, principalmente, no versionamento de projetos que precisam de prompt para funcionar e não necessariamente prompts que nós desenvolvedores utilizamos no dia a dia para melhorar a nossa produtividade, beleza? Então, vamos nessa porque a gente tem bastante coisa legal aí para a gente ver.

---

← [Role Specification como Orquestrador](../m05-prompt-para-execucao-de-agentes/fc06-m05-a11-role-specification-como-orquestrador.md) · [Prompts para produtividade em equipe](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a02-prompts-para-produtividade-em-equipe.md) →
