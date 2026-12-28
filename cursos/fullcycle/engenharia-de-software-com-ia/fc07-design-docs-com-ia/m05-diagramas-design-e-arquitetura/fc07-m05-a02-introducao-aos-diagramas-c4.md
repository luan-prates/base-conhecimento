---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Diagramas - Design e Arquitetura"
aula: 2
titulo: "Introdução aos diagramas C4"
duracao: "04:21"
status: transcrita
conteudo_id: 17071
video_id: "90dbb790-87fa-4a65-ad5e-571123bc0c8a"
temas: []
---

# Introdução aos diagramas C4

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Diagramas - Design e Arquitetura](fc07-m05-diagramas-design-e-arquitetura.md)

← [Introdução a diagramas](../m05-diagramas-design-e-arquitetura/fc07-m05-a01-introducao-a-diagramas.md) · [C1-System Context](../m05-diagramas-design-e-arquitetura/fc07-m05-a03-c1-system-context.md) →

## Resumo da plataforma

### Modelo C4 como documentação arquitetural em camadas
O modelo C4 organiza a arquitetura do mesmo sistema em níveis progressivos de detalhe. Em vez de concentrar tudo em um único diagrama, ele separa contexto, containers, componentes e código para que cada visão responda a uma pergunta diferente. Isso reduz ambiguidade na comunicação arquitetural e permite aprofundar a análise sem perder coerência entre as camadas. Retomando a ideia de diagramas como redução de custo cognitivo, o ganho aqui está em estruturar essa redução de forma sistemática.

### Os quatro níveis: C1, C2, C3 e C4-Code
C1, C2, C3 e C4-Code representam quatro profundidades de leitura do mesmo sistema. O C1 mostra o sistema em seu ambiente, incluindo usuários e sistemas externos; o C2 mostra os containers que compõem a solução; o C3 detalha os componentes internos de um container; e o C4-Code, quando necessário, aproxima a documentação da organização do código. A utilidade do modelo está justamente nessa progressão: sair de uma visão macro e chegar ao detalhe estrutural sem trocar de domínio nem reconstruir a explicação do zero.

### Leitura progressiva do mesmo sistema
A leitura progressiva é a regra central do C4: cada nível aprofunda o anterior, em vez de substituí-lo. Isso evita diagramas superlotados e permite adaptar a explicação ao público, à decisão técnica e ao tipo de dúvida em discussão. Em uma conversa executiva, o contexto pode bastar; em uma revisão de implementação, componentes ou código passam a ser mais úteis. O valor não está em produzir todos os níveis sempre, mas em escolher o nível certo para a pergunta certa.

### c4model.com como referência oficial
O site c4model.com funciona como a referência oficial para entender a proposta do modelo, sua terminologia e os tipos de diagrama esperados. Como foi escrito por Simon Brown, criador do C4, ele serve como fonte primária para alinhar nomenclatura e intenção arquitetural. Isso é especialmente importante quando times diferentes usam o termo “C4” de forma vaga ou incompleta. Consultar a referência oficial reduz interpretações divergentes e melhora a consistência da documentação.

### Structurizr no ecossistema C4
Structurizr é uma ferramenta associada ao ecossistema C4 que ajuda a modelar uma base arquitetural e visualizar os diagramas derivados dela. A ideia central é manter uma representação estruturada do sistema e explorar diferentes visões a partir dessa base, em vez de desenhar cada diagrama manualmente e de forma isolada. Esse tipo de abordagem favorece consistência entre níveis e facilita evolução da documentação ao longo do tempo. Para equipes que querem operacionalizar C4 com menos esforço manual, Structurizr é uma referência importante.

### PlantUML como meio textual de geração
PlantUML é um meio textual comum para gerar diagramas C4 sem depender de edição gráfica manual. A definição do diagrama passa a ser escrita em texto, o que permite versionamento, revisão e automação com o mesmo fluxo já usado em desenvolvimento de software. Isso combina bem com a proposta do capítulo de gerar e manter diagramas a partir de documentos-fonte. Quando a equipe quer integrar arquitetura ao repositório e ao processo de revisão, a abordagem textual reduz atrito operacional.

### IA como apoio à interpretação arquitetural
A IA pode apoiar a interpretação arquitetural ao ler descrições do sistema e inferir contexto, fronteiras, relações e níveis de detalhe compatíveis com o modelo C4. O ponto importante não é apenas desenhar caixas e setas, mas ajudar a transformar uma base textual em visões arquiteturais úteis para análise, refatoração e geração de artefatos técnicos. Esse apoio depende de uma estrutura clara de leitura, e o C4 oferece exatamente essa moldura conceitual. Ainda assim, a validação humana continua sendo necessária para confirmar se a interpretação corresponde ao sistema real.

### Rate Limiter como exemplo contínuo
Retomando o exemplo do Rate Limiter, o avanço agora não está no domínio do problema, mas na forma de observá-lo em camadas. O mesmo sistema será lido em contexto, containers, componentes e código, sem trocar de exemplo a cada aprofundamento. Isso permite acompanhar como uma única solução arquitetural muda de escala conforme a pergunta fica mais ampla ou mais detalhada. A próxima etapa natural dessa progressão é o C1, que mostra o Rate Limiter no seu ambiente externo.

## Transcrição

**[00:00]** Bom, pessoal, então, conforme eu falei no vídeo anterior, vamos agora mergulhar um pouco nesse mundo dos diagramas, tá? Diagrama C4, tá? O que, resumidamente, é um diagrama C4? Depois eu vou deixar, inclusive, aqui pra você o site oficial do Simon Brown, que é um camarada que criou esse formato de diagrama, mas a ideia é o seguinte. A Diagrama C4, na realidade, é um modelo para representar a arquitetura em diversos níveis de detalhes. Ele organiza a visualização de como o sistema se relaciona com os usuários e sistemas externos, quais containers o compõem, como cada parte interna é estruturada e, se necessário, como o código está organizado. Essa estrutura também facilita para que os agentes de A possam entender o contexto do sistema, permitindo análise, refatoração e geração de artefatos técnicos com mais precisão.

**[01:00]** Então, o que você pode tirar aqui desse parágrafo que eu coloquei? É o seguinte, o diagrama C4 consegue representar o nosso sistema e com quem o nosso sistema se conversa. Mas o ponto interessante do diagrama C4 é o nível de granularidade que esse tipo de diagrama tem. E ele chama C4 porque existem quatro Cs no final das contas. Então, a gente tem o C1, o C2, o C3 e o C4. E cada um desses C's tem um nível de cobertura em relação à parte de detalhes. Então isso é interessante porque você consegue ver o sistema de um nível extremamente alto, mas ao mesmo tempo você consegue ver o sistema de um nível extremamente baixo. Antes de eu seguir, inclusive aqui com a apresentação, galera, eu queria recomendar que vocês acessassem depois esse site, ele chama c4model.com e, basicamente, se você olhar aqui embaixo, fala que esse é o site oficial do diagrama C4 que foi escrito pelo Simon Brown. O Simon Brown é o camarada que criou esse diagrama, inclusive existe diversos workshops, vídeos no YouTube, etc, dele falando isso.

**[02:16]** inclusive ferramentas que ele chegou a criar e etc., que ajudam a gerar esses diagramas também de uma forma bem interessante, tá? Mas, aqui fica uma referência bem interessante, onde ele acaba explicando e trazendo os tipos de diagramas, e você vai perceber que nós temos o System Context Diagram, aqui, o Container, a Component e o Code, tá? E, baseado nesses quatro tipos de diagrama, O nosso objetivo aqui é como que eu consigo gerar esse cara, porque existem diversas ferramentas para fazer. Inclusive o Simon Brown, se eu não me engano, ele tem, ou ele é uma empresa, alguma coisa desse tipo, que tem uma ferramenta chamada Structurizer, que ajuda muito você conseguir pegar uma base, e conseguir brincar pelos aspectos que esse sistema tem através dessa base, desse Structurizer, para que você consiga ver os diagramas, tá? Mas, normalmente, é muito comum de a gente trabalhar com Plant, UML, plant UML, para fazer esses tipos de geração. Então, essa era a ideia que eu queria deixar claro aqui para você. C4 são quatro níveis de profundidade para você entender o seu sistema e, novamente, para a gente sempre ajustar as expectativas aqui, galera.

**[03:34]** Meu ponto aqui não é dar aula de C4 pra vocês, tá? Meu ponto aqui é como que facilmente você consegue entender a ideia dos diagramas C4 e como que a gente consegue fazer com que a IA nos ajude nesse processo, tá bom? E recomendo, claramente, depois, que você se aprofunde um pouco mais, entenda um pouco melhor sobre isso porque Esses diagramas, eles não são aqueles diagramas extremamente difíceis de entender e chatos de olhar, tá? Então, eu acho que fica aí a dica para você se aprofundar um pouco depois, beleza? No nosso próximo vídeo, nós vamos aí conseguir entender um pouco melhor sobre o nosso C1, tá? O System Context ali pra gente. Vamos nessa!

---

← [Introdução a diagramas](../m05-diagramas-design-e-arquitetura/fc07-m05-a01-introducao-a-diagramas.md) · [C1-System Context](../m05-diagramas-design-e-arquitetura/fc07-m05-a03-c1-system-context.md) →
