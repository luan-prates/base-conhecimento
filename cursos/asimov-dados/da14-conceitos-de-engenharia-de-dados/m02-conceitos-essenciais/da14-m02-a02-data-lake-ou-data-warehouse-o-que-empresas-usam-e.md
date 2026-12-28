---
tipo: aula
curso: "Analista de Dados"
disciplina: "Conceitos de engenharia de dados"
modulo: "Conceitos essenciais"
aula: 2
titulo: "Data Lake ou Data Warehouse? O que empresas usam (e por quê)"
duracao: "04:32"
status: transcrita
conteudo_id: 63882
video_id: "ce732c14-5ce2-4450-b30b-70fab27c195c"
temas: []
---

# Data Lake ou Data Warehouse? O que empresas usam (e por quê)

[Analista de Dados](../../00-analista-de-dados.md) › [Conceitos de engenharia de dados](../da14-conceitos-de-engenharia-de-dados.md) › [Conceitos essenciais](da14-m02-conceitos-essenciais.md)

← [ETL e o pipeline de dados – como os dados chegam até os analistas](../m02-conceitos-essenciais/da14-m02-a01-etl-e-o-pipeline-de-dados-como-os-dados-chegam.md) · [As ferramentas dos engenheiros de dados que você também pode aprender](../m02-conceitos-essenciais/da14-m02-a03-as-ferramentas-dos-engenheiros-de-dados-que-voce.md) →

Material: <https://drive.google.com/file/d/1yAIr-tPxsDI3Asu1gOCBNrUB4ivHDV3_/view?usp=drive_link>

## Transcrição

**[00:00]** Fala galera! Nessa aula aqui, eu quero explicar alguns termos essenciais dentro da parte de rede de dados, que é Big Data, Data Lake e Data Warehouse. Bom, quando a gente fala de Big Data, a gente está falando de volumes muito grandes de dados, que chegam o tempo todo e que precisam ser armazenados e organizados. Pense, por exemplo, na quantidade de conversas que todas as pessoas no mundo inteiro estão tendo com o chat GPT, ou em como armazenar todas as imagens que estão subindo o tempo todo para o Instagram. Mas mesmo se a gente não for para empresas tão grandes, mesmo em empresas menores, não é difícil gerar terabytes de dados, seja com um sistema online, seja com cadastro de usuários, por exemplo. E o desafio é conseguir olhar para todo esse volume de dados e transformar isso em alguma informação que seja útil de fato.

**[00:49]** E para lidar com esse Big Data, surgiram duas principais infraestruturas ou ideias, conceitos, que são o Data Lake e o Data Warehouse. Bom, Data Lake, na tradução para o inglês, significa lago de dados. E a gente pode realmente pensar nele como uma caixa d'água gigante, onde a gente vai só despejando todos os dados que a gente tiver. Então, planilhas, PDFs, mensagens, dados de marketing, logs de sistema, vídeos, fotos, tudo a gente só vai jogando dentro desse Data Lake. Pela analogia com um lago de verdade, é como se cada um desses dados fosse uma nova gotinha chegando num lago imenso. No momento que chegou ali, eu já não sei mais onde essa gotinha está, ela se mistura com todo o resto da água, e é essa a ideia ou conceito que a gente teria num Data Lake.

**[01:37]** Tudo acaba misturado, sem muita ordem. E isso é feito propositalmente, porque o importante num Data Lake é que os dados sejam armazenados da forma mais rápida, precisa e barata possível. Eu não estou preocupado em organizar, em descobrir, isso eu vou deixar para depois, mas eu tenho que garantir que os dados estejam lá e que sejam coletados rapidamente. Pensa aí, por exemplo, na Netflix, que armazena bilhões de eventos que cada uma das pessoas assistindo gera o tempo todo. Por exemplo, quem assistiu a qual filme, qual série, quando, por quanto tempo, quanto do filme ou da série ela olhou, tudo isso vai sendo armazenado instantaneamente em algum Data Lake gigante, e depois eles vão se preocupar em organizar. E do outro lado, a gente tem o Data Warehouse. O Warehouse seria um depósito, mas a gente pode pensar quase como se fosse um supermercado, porque os dados vão ficar todos organizados em uma estrutura fixa, quase como se estivessem expostos em uma prateleira de um supermercado.

**[02:33]** Então, vai ficar tudo muito bem organizado, muito bem definido, vão ter etiquetas, vão ter categorias, de forma que outras pessoas consigam entrar e pegar exatamente os produtos do mercado, os dados que tenham interesse. Se a gente pensar no nosso processo de ETL, só vão entrar em um Data Warehouse aqueles dados que já passaram pelas etapas de limpeza e de organização, que já estão prontos para consumo, por assim dizer. Esses são os dados perfeitos para os usuários finais, que são as pessoas que vão criar dashboards, vão querer analisar algum tipo de dado de venda, vão querer fazer algum tipo de previsão, por exemplo. Então, analista de dados, gerentes, todos eles podem entrar nesse Data Warehouse e consumir os dados que estão ali organizados. Bom, eu sei que vocês vão me perguntar qual é que é melhor e a resposta é que depende. Não existe uma abordagem melhor de forma absoluta.

**[03:19]** Se o importante é armazenar dados o mais rápido possível, com baixo custo, e vocês não se preocupam com organização, vocês podem usar o Data Lake. Se a parte de organização e disponibilizar esses dados de forma organizada fizer sentido, então vocês precisam de um Data Warehouse. E na realidade, vocês não precisam definir entre um e outro, tem muita empresa que usa as duas abordagens. Então, em um primeiro momento, os dados são jogados dentro de um Data Lake e ao longo do tempo eles vão sendo organizados e colocados de forma organizada e catalogada dentro de um Data Warehouse. Essa abordagem híbrida é conhecida como Data Lake House, é um nome meio estranho, mas esse é o nome que ficou. Então, resumindo, quando a gente fala de Big Data, a gente está falando de dados muito volumosos, a gente vai precisar de estratégias específicas para conseguir armazenar, processar e analisar eles.

**[04:07]** Duas dessas estratégias são o Data Lake, que armazenam dados de forma desorganizada, mas de forma também rápida e barata, e Data Warehouses, que organizam os dados em prateleiras, como se fossem, que ficam disponíveis para qualquer pessoa que tiver interesse em olhar e selecionar alguns daqueles dados. Beleza, galera? Na próxima aula, a gente vai mencionar e explicar um pouquinho sobre as ferramentas de fato que um engenheiro de dados utiliza no dia a dia. Até lá!

---

← [ETL e o pipeline de dados – como os dados chegam até os analistas](../m02-conceitos-essenciais/da14-m02-a01-etl-e-o-pipeline-de-dados-como-os-dados-chegam.md) · [As ferramentas dos engenheiros de dados que você também pode aprender](../m02-conceitos-essenciais/da14-m02-a03-as-ferramentas-dos-engenheiros-de-dados-que-voce.md) →
