---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 6
titulo: "Registry e estrutura de pastas"
duracao: "04:30"
status: transcrita
conteudo_id: 16719
video_id: "f8235689-5f76-460c-9db9-092cffc13285"
temas: []
---

# Registry e estrutura de pastas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Prompts utilizados por projetos de IA](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a05-prompts-utilizados-por-projetos-de-ia.md) · [Visão geral com prompt.yaml](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a07-visao-geral-com-prompt-yaml.md) →

## Resumo da plataforma

### `registry.yml` como índice operacional
Retomando o registry já definido anteriormente, a implementação concreta começa com um arquivo como `registry.yml` dentro da pasta de prompts. Esse arquivo funciona como catálogo navegável da aplicação: cada entrada aponta para um prompt específico e concentra campos úteis para carregamento, rastreabilidade e manutenção. A vantagem do YAML aqui não é conceitual, mas prática: ele oferece estrutura legível por humanos e simples de consumir por código. Se o projeto preferir banco de dados ou outra forma de armazenamento, a exigência continua a mesma: existir um registro central dos prompts disponíveis.

### Campos mínimos de uma entrada no registry
Uma entrada do registry pode conter, por exemplo, `description`, `version`, `path` e `model`. Esses campos resolvem perguntas operacionais diretas: o que o prompt faz, qual versão está ativa, onde o arquivo está fisicamente e com qual modelo ele foi pensado para execução. O conjunto exato não é fixo; ele deve acompanhar a necessidade do projeto, inclusive com campos opcionais e metadados adicionais. O ponto decisivo é manter um esquema consistente o suficiente para que pessoas e código localizem o prompt sem depender de convenções implícitas.

### Categorização por grupos funcionais
A organização do registry pode começar por grupos como `Agents`, reunindo prompts relacionados a um mesmo papel de execução. No exemplo, `Code Review` e `Pull Request` aparecem como dois itens desse agrupamento, o que torna a navegação mais previsível para quem mantém a aplicação. Essa categorização não precisa seguir um único padrão universal; ela deve refletir a forma como o sistema pensa seus prompts. Se a aplicação for orientada por agentes, agrupar por agentes tende a produzir menos ambiguidade do que uma pasta genérica sem semântica de domínio.

### Separação física entre `prompts` e código-fonte
A pasta `prompts` deve ficar apartada do código-fonte da aplicação como uma fronteira física explícita. Essa separação reduz mistura entre lógica de software e artefatos textuais que controlam comportamento do sistema, além de deixar claro quem está alterando código e quem está alterando prompt. Em manutenção, isso facilita revisão, navegação no repositório e definição de responsabilidades. A regra prática é simples: o prompt mora em uma área própria do projeto, não espalhado entre arquivos de implementação.

### Estrutura por ID do prompt
Cada prompt pode ter uma pasta com o mesmo ID usado no registry, criando um vínculo direto entre índice e sistema de arquivos. Isso elimina mapeamentos informais e reduz erro humano na hora de localizar o artefato correto. Quando alguém lê o `path` no registry, encontra uma estrutura coerente com o identificador lógico do prompt. Essa simetria também simplifica automações futuras, porque o carregamento pode assumir uma convenção estável entre registro e diretório.

### Estrutura por versão dentro da pasta do prompt
Dentro da pasta identificada pelo ID, a organização por versão materializa no disco o versionamento já tratado anteriormente. Em vez de depender apenas do histórico do Git, o projeto passa a expor explicitamente qual conteúdo pertence a cada versão do prompt. Isso ajuda comparação, rollback e inspeção local sem exigir leitura de diffs para tudo. A convenção exata pode variar, mas a ideia central é manter as versões visíveis e separadas no filesystem.

### `README` como documentação operacional do prompt
Ao lado das versões, um `README` resume o contexto necessário para uso correto do prompt. No exemplo, ele registra finalidade, modo de uso, variáveis de entrada, local de utilização e changelog, permitindo que qualquer pessoa entenda rapidamente como aquele artefato entra no sistema. Esse arquivo não substitui os metadados estruturados nem o conteúdo raw do prompt; ele conecta intenção, operação e histórico em linguagem humana. Sem essa camada, o risco não é só confusão documental, mas integração incompleta do prompt com o software.

### Consequência prática da falta de documentação
Quando a documentação do prompt é insuficiente, o sistema pode deixar de fornecer variáveis, contexto ou dados exigidos pelo template. O problema não aparece apenas como desorganização: ele pode se manifestar como falha funcional, comportamento inconsistente ou uso incorreto do prompt por outros desenvolvedores. Por isso, a estrutura física não termina no arquivo do prompt; ela inclui também os artefatos que explicam como ele deve ser consumido. A pasta bem organizada reduz erro operacional antes mesmo de qualquer teste automatizado.

## Transcrição

**[00:01]** Bom pessoal, agora que eu espero que tenha ficado um pouco mais claro aí pra você em relação a esses tipos de prompts, que na minha opinião eles são muito críticos, eu vou trazer aqui pra vocês algumas demonstrações pra mostrar de como que você pode organizar tudo isso aí, beleza? Então, deixa eu ir aqui pra minha IDE, tá? E eu quero trazer aqui alguns pontos para que fique bem claro aqui como é que essa parada toda funciona, tá? Então, o negócio é o seguinte... Se você olhar aqui, eu estou com um arquivo chamado registry.yml, tá? Então, isso aqui é uma sugestão, é algo que eu utilizo e funciona super de boas, mas você pode utilizar o que você quiser para fazer esse tipo de coisa.

**[00:48]** E aqui, na realidade, o que eu posso fazer? Eu posso categorizar os meus prompts por tipo de prompts, eu posso categorizar os meus prompts por qualquer coisa, de forma geral. Nesse caso aqui, eu criei algo chamado Agents, e aqui eu tenho prompts de dois caras, são dois prompts aqui. Um é para fazer Code Review e o outro para fazer Pull Request. Então, no meu camarada aqui, eu tenho um campo chamado Description, eu tenho a versão desse prompt, eu tenho o caminho onde esse prompt está armazenado, Eu tenho um modelo onde esse prompt está utilizando. Lembrando que esses campos todos você pode definir de acordo com a necessidade do seu projeto, você pode criar campos opcionais, você pode colocar campo de metadados e aí colocar bastante coisa ali dentro, mas o grande ponto que eu estou querendo trazer aqui é que perceba que eu estou trabalhando com arquivo .yml.

**[01:51]** e o arquivo.yml consegue trazer algo bem estruturado para a gente. Beleza? Agora, Wesley, não quero trabalhar com arquivo.yml. Beleza, trabalhe com banco de dados, trabalhe da forma como você quiser. O ponto importante é que você tem que ter um catálogo, um registro, onde você tem o seu prompt. Beleza? Então, estou trabalhando aqui com o yml, mas você pode ter outros approaches caso você queira aí também. Maravilha? Bom, uma vez que eu tenho aqui esse meu registry, ele está dentro da pasta prompts. Então, eu recomendo que a pasta prompts do seu projeto esteja totalmente apartada do código fonte. O que isso significa? Que o código fonte da minha aplicação não tem nada a ver, de forma geral, fisicamente, onde estão as pastas do meu prompt. Basicamente, é isso que eu estou querendo dizer. Ou seja, quem está mexendo nessa pasta é responsável por mexer com o prompt. Beleza? E aqui, tá?

**[02:57]** dá uma forma interessante que eu recomendo que você faça dessa forma ou que pense de uma forma criativa, mas que utilize a mesma linha de raciocínio. Então, eu tenho aqui o nome da minha pasta, obviamente, com o mesmo ID do meu prompt, basicamente aqui. E, nesse caso aqui, olha só, eu tenho dentro da minha pasta a versão do meu prompt, Beleza? E eu tenho aqui um readme do que se trata esse meu prompt aqui. Se você perceber aqui nesse meu readme, deixa eu fechar esse cara aqui, deixa eu fechar meu registry para você conseguir ver, eu estou colocando que é um agente de Code Review especializado em fazer uma revisão rigorosa, o uso, e eu estou colocando quais são as variáveis de entrada, aonde que ele é utilizado, o changelog aqui de como que esse cara foi trabalhado.

**[03:52]** Então, aqui é um exemplo simples, mas de um readme, para que qualquer pessoa que entre nesse prompt entenda para que ele serve, quais são as documentações que a gente vai precisar nele. E o porquê eu estou falando de documentação? Porque... Sem essa documentação, você pode fazer com que esse prompt não passe. E você também pode fazer com que o seu software não traga todas as informações que são necessárias que esse prompt acaba precisando. Beleza? Então, no próximo vídeo, eu vou aprofundar mais aqui para você, para que a gente olhe esses arquivos todos aqui. Beleza? Então, vamos nessa!

---

← [Prompts utilizados por projetos de IA](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a05-prompts-utilizados-por-projetos-de-ia.md) · [Visão geral com prompt.yaml](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a07-visao-geral-com-prompt-yaml.md) →
