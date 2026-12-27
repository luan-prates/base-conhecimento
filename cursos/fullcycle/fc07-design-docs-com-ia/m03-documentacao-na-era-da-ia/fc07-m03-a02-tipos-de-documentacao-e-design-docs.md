---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Documentação na era da IA"
aula: 2
titulo: "Tipos de documentação e Design Docs"
duracao: "05:42"
status: transcrita
conteudo_id: 16965
video_id: "10f5aa45-4868-466f-9f40-5f39d0691a1d"
temas: []
---

# Tipos de documentação e Design Docs

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Documentação na era da IA](fc07-m03-documentacao-na-era-da-ia.md)

← [Documentação na era da IA](../m03-documentacao-na-era-da-ia/fc07-m03-a01-documentacao-na-era-da-ia.md) · [PRDs - Product Requirement Document](../m03-documentacao-na-era-da-ia/fc07-m03-a03-prds-product-requirement-document.md) →

## Resumo da plataforma

### Taxonomia dos tipos de documentação
Documentação de software se organiza melhor quando cada categoria responde a uma pergunta diferente do projeto. Documentação de produto define o que será construído e por que isso existe; documentação de design e arquitetura define como a solução será implementada; documentação de infraestrutura define onde e com quais recursos a solução será provisionada. A camada operacional cobre como manter a aplicação em funcionamento, enquanto conhecimento e referência registram como trabalhar no contexto do sistema. Essa separação evita que documentos misturem objetivos incompatíveis e melhora a comunicação entre produto, engenharia e operação.

### Documentação de produto versus Design Docs
A fronteira principal está entre intenção de produto e decisão técnica. Produto descreve escopo, objetivo e motivação; não detalha a estrutura técnica necessária para implementar a solução. Design docs começam quando a discussão sai do “o quê” e “por quê” e entra no “como”, “onde”, “como manter” e “como trabalhar”. Essa distinção é central porque o restante do capítulo trata PRD como documento de produto e design docs como documentos técnicos complementares, não como sinônimos.

### Design Docs como guarda-chuva de documentos técnicos
Design docs não formam um único documento universal, mas um conjunto de artefatos técnicos com finalidades diferentes. Entram nesse guarda-chuva documentos de design e arquitetura, infraestrutura, operação e conhecimento técnico de referência, porque todos orientam a construção, provisão, manutenção e evolução do software. Chamar qualquer documento de design doc apaga diferenças importantes de público, profundidade e uso. Tratar design docs como categoria técnica ajuda a escolher formato, nível de detalhe e momento de criação de cada documento.

### Mapeamento funcional: o quê, por quê, como, onde, como manter, como trabalhar
Um mapa simples resolve boa parte da ambiguidade documental: produto responde o quê e por quê; design e arquitetura respondem como; infraestrutura responde onde e com o quê; operacional responde como manter; conhecimento e referência respondem como trabalhar. Esse mapeamento funciona como vocabulário comum do time e reduz confusão sobre o papel de cada artefato. Quando um documento tenta responder tudo ao mesmo tempo, ele tende a ficar genérico, redundante ou difícil de manter. Separar por função torna a documentação mais útil tanto para pessoas quanto para sistemas de IA.

### Implicações práticas para o projeto
Cada tipo de documentação representa uma necessidade diferente do projeto e, por isso, exige decisões diferentes de escopo, timing e granularidade. Um documento técnico não precisa repetir a justificativa de produto inteira, assim como um documento de produto não precisa antecipar detalhes de provisionamento ou operação. A escolha do tamanho e da profundidade do documento depende da situação: o tipo correto de documento vem antes do template correto. Essa visão mais crítica evita produzir artefatos extensos, mas pouco acionáveis.

### IA apoiando geração e manutenção de documentação
A documentação já foi posicionada anteriormente como contexto operacional para IA; aqui, o avanço está em organizar esse contexto por categoria documental. Quando os tipos de documento estão bem delimitados, a IA consegue gerar artefatos mais coerentes com o objetivo de cada um, em vez de misturar requisitos, arquitetura e operação no mesmo texto. A mesma lógica vale para manutenção: atualizar um documento fica mais simples quando seu papel está claramente definido. Estrutura documental clara melhora tanto a produção quanto a preservação do contexto ao longo do tempo.

### Prompt Engineering aplicado à documentação
Prompt Engineering ganha relevância porque a qualidade do documento gerado depende da instrução dada à IA sobre tipo, objetivo, escopo e profundidade do artefato. Pedir “gere um design doc” é vago; pedir um documento técnico de arquitetura, infraestrutura ou operação produz saídas mais úteis porque a categoria já delimita o conteúdo esperado. Isso transforma prompt em mecanismo de operacionalização da taxonomia documental. Quanto mais claro o enquadramento do documento, maior a chance de a IA gerar e manter artefatos consistentes.

## Transcrição

**[00:01]** Agora, galera, chegou um ponto muito, mas muito importante aqui da nossa disciplina, que é em relação aos tipos de documentação. Por que eu estou dizendo isso? Porque a nossa disciplina, principalmente, o foco dela é em design docs, ou seja, documentos, vamos dizer assim, de design. Agora, o que acontece que a gente tem que ter uma clareza enorme na hora de fazer documentação ou os famosos design docs? Você tem que ter uma clareza do que faz parte de Design Docs e do que não faz parte de Design Docs. Então, normalmente, a gente tem diversos tipos de documentação. A gente tem documentações que têm muito foco no produto. E o que isso significa? Significa define o quê e o porquê.

**[00:56]** Toda vez que você vai desenvolver um software, esse software por si é um produto, e esse produto, a gente tem a definição do que é esse produto e o porquê que esse produto está sendo criado. Então, nós temos documentações mais focadas especificamente na área de produtos. Agora, Além da documentação de produto, nós temos documentações de design e arquitetura, ou seja, é o como. Então o produto define o quê e o porquê. O design e arquitetura define como que a gente vai fazer isso, tá? A infraestrutura, ou seja, a gente tem documentações de infraestrutura, elas vão falar o quê? Onde e com o quê a gente vai fazer o nosso produto? Ou seja, aonde que eu vou provisionar esse meu produto? E com o quê? Quais ferramentas? Qual plataforma? Como que isso vai ser? Tá?

**[01:55]** E a gente tem a parte operacional, ou seja, como que eu vou manter a minha aplicação. E também eu tenho documentações de conhecimento e referência, que no final das contas significa como trabalhar. Então, se você entender essas categorizações, eu acho que vai ficar cada vez mais claro a gente manter um nível de comunicação nessa disciplina, que a gente fale a mesma língua. Obviamente, essas categorias que eu estou falando aqui para vocês, em algumas empresas, elas podem ser chamadas de outros nomes e etc, mas a nossa questão aqui é você entender a ideia, tá? E tudo isso que eu coloquei entre parênteses é muito importante para que você consiga entender, né? Por que que a gente tem tipos de documentação e o que que aquele tipo de documentação representa para o projeto. Então, o produto define o quê e o porquê.

**[02:58]** design e arquitetura fala pra gente como, infraestrutura fala onde e com o que, operacional como que eu mantenho e o conhecimento e documentações de conhecimento e referência é como que eu vou trabalhar. Agora, o ponto importante é que quando a gente está falando de documentações, de design e arquitetura, infraestrutura, operacional e conhecimento e referência, Esses tipos de documentação são o que a gente chama de design docs. Então, claramente para você, pense o seguinte, design docs normalmente sempre vão ser documentações de nível técnico. de nível de como você desenha o seu software, para que esse software seja provisionado, mantido, e quais são as guidelines que eu vou ter, ou metodologias, etc., que eu vou utilizar para desenvolver esse software.

**[03:55]** Então, é muito comum você ver no mercado pessoas falando que qualquer coisa é Design Docs, ou que Design Docs é apenas uma única coisa, ou um único documento. Não, entenda que Design Docs acabam sendo um conjunto de documentos, onde cada conjunto de documentos tem objetivos diferentes, E esses objetivos podem estar dentro dessas categorias que eu acabei trazendo aqui para você. E durante essa disciplina, basicamente, o que a gente vai fazer é entender, na realidade, quais são os principais design docs que a gente tem dentro dessas categorias, você vai ver como é que são esses caras, aí eu vou mostrar templates desses caras pra vocês, e você também vai ter prompts que vão te ajudar a também gerar essas documentações, tá? Então, eu acho que o nosso ponto principal aqui é exatamente esse, que você tenha uma clareza.

**[04:57]** clareza, claro, ficou bonito, né? Mas que você tenha ali uma visão mais crítica agora do que é design docs pra você, o que você precisa, em qual situação, como, quando, qual tamanho do documento e coisas desse tipo. E o mais interessante de tudo isso que é tendo a IA por trás, nos ajudando a criar, a gerar essas documentações. E por isso que a parte de Prompt Engineering brilha nesses aspectos, porque simplesmente é um caminho muito forte para que a gente faça com que essas documentações sejam geradas, se elas sejam mantidas e etc. Beleza? Então, vamos nessa!

---

← [Documentação na era da IA](../m03-documentacao-na-era-da-ia/fc07-m03-a01-documentacao-na-era-da-ia.md) · [PRDs - Product Requirement Document](../m03-documentacao-na-era-da-ia/fc07-m03-a03-prds-product-requirement-document.md) →
