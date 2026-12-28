---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 7
titulo: "Visão geral com prompt.yaml"
duracao: "03:53"
status: transcrita
conteudo_id: 16721
video_id: "319b528d-d663-4943-a249-8a2284626dce"
temas: []
---

# Visão geral com prompt.yaml

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Registry e estrutura de pastas](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a06-registry-e-estrutura-de-pastas.md) · [Executando testes automatizados](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a08-executando-testes-automatizados.md) →

## Resumo da plataforma

### Estrutura declarativa do `prompt.yml`
`prompt.yml` transforma o prompt em um artefato estruturado, com campos explícitos em vez de texto solto. Isso permite separar o contrato do prompt em partes como identificação, versão, variáveis de entrada e template final. Retomando a organização já estabelecida com registry, README e versionamento por pasta, a novidade aqui é que o comportamento esperado do prompt começa a ser descrito em um formato legível por humanos e ferramentas. YAML ajuda justamente porque mantém boa legibilidade e, ao mesmo tempo, facilita validação e automação.

### Campo `type: prompt`
O campo `type: prompt` explicita a natureza do arquivo e funciona como convenção de interoperabilidade. Ele não serve apenas para leitura humana: também alinha o artefato a padrões usados por ferramentas de gestão, como o LangSmith. Essa convenção reduz ambiguidade quando o mesmo ecossistema pode conter outros tipos de arquivos estruturados. Em um pipeline automatizado, esse campo ajuda a identificar rapidamente como o documento deve ser tratado.

### `id` e `version` como identidade operacional
`id` identifica o prompt de forma estável, enquanto `version` indica qual variante daquele prompt está sendo usada naquela pasta. Esses campos conectam o arquivo ao restante da governança já definida no projeto, sem depender apenas do nome do diretório. Quando o carregamento, a auditoria ou os testes precisam apontar exatamente qual prompt foi executado, essa identidade explícita evita inferências frágeis. O arquivo deixa de ser apenas conteúdo textual e passa a carregar sua própria identificação operacional.

### `input variables` como contrato de entrada
`input variables` lista todas as variáveis que o template espera receber. Isso formaliza o contrato de entrada do prompt e torna visível, antes da execução, quais dados precisam existir para que a montagem seja válida. A consequência prática é simples: se uma variável foi declarada, ela precisa aparecer de forma coerente no template e nos testes. Esse campo também prepara o terreno para validações automáticas e para integração segura com código.

### `template` como corpo parametrizado do prompt
O campo `template` contém o texto efetivo do prompt, mas agora dentro de uma estrutura que declara seu contexto de uso. A vantagem não está em mudar o conteúdo em si, e sim em torná-lo parametrizável e verificável junto com as variáveis que ele consome. Quando as `input variables` aparecem dentro do template, o prompt passa a ter um contrato mais claro entre definição e execução. Isso é o que viabiliza testes estruturais sem depender ainda de julgamento subjetivo da qualidade da resposta.

### Por que YAML amplia a testabilidade
Markdown continua válido para prompts, mas YAML oferece mais potencial quando o objetivo inclui automação. Como os campos ficam separados e nomeados, fica mais fácil inspecionar variáveis, validar presença de metadados e acoplar testes ao artefato. A diferença prática não é “texto bom versus texto ruim”, e sim “estrutura livre versus estrutura verificável”. Em projetos com pipeline, essa verificabilidade pesa mais do que a conveniência de edição pura.

### `prompt.tests.yml` e testes estruturais de prompt
`prompt.tests.yml` descreve casos de teste declarativos para verificar se o prompt está montando e respondendo dentro de um contrato mínimo esperado. O foco aqui não é decidir se o prompt é excelente, mediano ou ruim; isso pertence a evaluation, já diferenciada anteriormente. O objetivo é confirmar que, dado um conjunto de entradas, o prompt gera uma saída compatível com a estrutura esperada. Em outras palavras, trata-se de um teste de integridade comportamental básica, próximo da ideia de “compilar” o prompt com segurança.

### Casos de teste com `inputs`
Cada caso de teste define um cenário concreto de execução, como um `basic code review`, e injeta valores nas variáveis declaradas pelo prompt. Se o prompt espera algo como `code.diff`, o teste precisa fornecer esse valor explicitamente em `inputs`. Isso conecta o contrato do `prompt.yml` ao uso real: as variáveis deixam de ser apenas nomes declarados e passam a receber dados de exemplo reproduzíveis. O resultado é um teste repetível, adequado para automação local ou em pipeline.

### `expectContains` como asserção mínima de saída
`expectContains` define palavras ou trechos que obrigatoriamente devem aparecer na saída gerada durante o teste. Essa estratégia não mede qualidade profunda, mas verifica se o comportamento básico esperado emergiu da execução. Em um cenário de code review, por exemplo, exigir certos termos ajuda a confirmar que o prompt respondeu dentro do domínio e da intenção definidos. É uma asserção simples, porém útil para detectar regressões grosseiras quando o template ou as variáveis mudam.

### Fluxo prático de implementação
A implementação segue uma sequência direta: criar a pasta da versão do prompt, definir o `prompt.yml` com `type`, `id`, `version`, `input variables` e `template`, e depois escrever um `prompt.tests.yml` com cenários nomeados, `inputs` e expectativas como `expectContains`. Retomando o prompt já organizado no projeto, a nova camada é o contrato executável: o que antes era apenas texto versionado agora também declara como deve ser testado. Quando esses testes entram na esteira de CI/CD, o projeto ganha uma verificação automática de que o prompt continua “compilando” após mudanças. Isso prepara o próximo passo, que é executar esses testes de forma prática.

## Transcrição

**[00:01]** Bom pessoal, agora que a gente entendeu um pouco essa lógica de ter um registro importante ali da sua aplicação, você pode ter também o readme e aqui a pasta com a versão desse prompt. Dentro dessa pasta aqui, você vai perceber que eu tenho um arquivo chamado prompt.yml e prompt.tests.yml, tá? E... como eu vou utilizar isso e o porquê isso importa. Então, vamos lá. Se eu for no meu prompt.yml, você vai ver que, nesse caso, eu não estou trabalhando com arquivo markdown. Existe certo e existe errado? Não, você pode trabalhar com markdown. Mas a gente tem algumas vantagens aqui nesse caso de trabalhar com yml, porque o yml, nesse caso, ajuda a gente muito.

**[00:50]** a estruturar as informações que a gente vai precisar. Então, o que acontece aqui? Eu tenho um type, dois pontos prompt, e o porquê que eu estou colocando esse type? Você vai perceber que depois a gente vai falar sobre LangSmith em relação à gestão de prompts. E esse é um padrão que o LangSmith acaba trabalhando, tá? Então, somente para você saber. id aqui é o nome do nosso prompt. a versão do nosso prompt, e aqui a gente começa a entrar com pontos importantes, que é input variables, onde são todas as variáveis que o seu prompt vai ter, e aqui a gente tem o template, onde você tem todo o conteúdo do seu prompt. Beleza? Então, é basicamente isso que a gente acaba tendo aqui. Em Markdown não, em YAML. Super tranquilo também, porque basta você copiar e colar aqui dentro e você vai ter toda essa estrutura. Mas, novamente, não é uma obrigatoriedade, você pode trabalhar com arquivos Markdown, mas dessa forma aqui você vai perceber que a gente tem bastante potencial para testes e coisas desse tipo. Se você perceber, todas essas variáveis, de alguma forma, estão sendo utilizadas aqui.

**[02:02]** dentro do próprio prompt. Beleza? Então, essa é uma ideia de como você pode organizar, seguindo, inclusive, uma convenção. Agora, o ponto interessante disso aqui é a parte de testabilidade, ou seja, testes. Ou seja, como eu sei se o meu prompt está compilando? Nesse caso aqui, eu tenho um arquivo chamado prompt.testes.yml. E aqui, como é que isso funciona no final das contas? eu posso ter diversos casos de teste em relação ao meu prompt. O que isso significa? Eu posso fazer um caso de teste caso ele faça uma verificação de um CodeReview. Agora, eu quero ter um caso de teste para garantir que, quando esse prompt rodou, ele teve tal comportamento com uma input diferente. Então, eu tenho diversas formas que eu posso querer fazer testes para ver se o meu prompt está de acordo com a estrutura que eu organizei. Então, perceba nesse caso aqui que eu não estou preocupado se ele é um prompt bom ou se é um prompt ruim. Então, nesse caso, se você olhar aqui, eu criei um caso de teste chamado basic code review, eu tenho aqui inputs, eu tenho o Code.diff e aqui a gente já entra na realidade nas variáveis, e aqui eu tenho o ExpectContents, é que uma vez que eu vou rodar os meus testes, o que vai acontecer no final das contas? Eu quero garantir que no final das contas essas palavras vão existir, no momento que eu rodar os meus testes, legal? No próximo vídeo, eu vou mostrar aqui para vocês como funcionam esses testes e você vai perceber que você pode ter testes automatizados que vão cair na sua esteira de CISD, que vão simplesmente garantir que os seus prompts, entre aspas, estejam compilando.

---

← [Registry e estrutura de pastas](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a06-registry-e-estrutura-de-pastas.md) · [Executando testes automatizados](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a08-executando-testes-automatizados.md) →
