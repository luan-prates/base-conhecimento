---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Como treinar uma LLM?"
aula: 1
titulo: "Primeira etapa – Processar toda a internet"
duracao: "05:13"
status: transcrita
conteudo_id: 65440
video_id: "a7f78d67-56c9-4e37-9bef-f9fdb5e52625"
temas: []
---

# Primeira etapa – Processar toda a internet

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Como treinar uma LLM?](as19-m02-como-treinar-uma-llm.md)

← [Transformers e LLMs](../m01-conhecendo-as-llms/as19-m01-a02-transformers-e-llms.md) · [Segunda etapa – Tokenização](../m02-como-treinar-uma-llm/as19-m02-a02-segunda-etapa-tokenizacao.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** Então beleza, até aqui vocês já entenderam que toda essa nova gama de modelos de inteligência artificial que a gente vê o tempo só foram possíveis por conta de um novo modelo matemático que foi proposto lá em 2017, que seria o Transformer, e o ponto chave do Transformer, ele aparece algumas vezes, isso aqui é um grande modelo matemático, mas a coisa que mais chama a atenção dele são o que se chamam de blocos de atenção, tem até um termo aqui, attention, attention, attention, isso aqui permite que essa rede consiga entender relações de contextos que existem às vezes de longo prazo num texto, por exemplo, que modelos anteriores não eram capazes de fazer, por isso inclusive o nome do artigo é Attention, Isola e Unida. Mas vamos explorar um pouquinho melhor, tá, eu tenho acesso agora a um modelo matemático que entenderia essas relações, mas como é que eu faço para ele poder absorver todo o conhecimento da raça humana, vamos dizer assim, e fixar nos seus parâmetros?

**[00:51]** Tudo começa nesse conjunto de dados aqui, o Common Crawl, o Common Crawl é uma organização, eu acho que sem fins lucrativos, se não me engano, é, sem fins lucrativos, tá aqui, fundada em 2007, que eles mantém ativos uma série de robôs que ficam simplesmente passeando na internet como um todo e salvando todos os sites em grandes arquivos de texto, simples assim. Então reparem que ele tem listado aqui, 250 bilhões de páginas através de 18 anos, ele é um grande, grande, grande conjunto de dados, gigantescos, e que é utilizado em várias e várias áreas de pesquisa, e vocês poderiam entrar aqui no site do Common Crawl, por exemplo, vir aqui, escolher algum desses crawls, por exemplo, esse aqui é o Common Crawl de maio de 2025, tá, mês passado, e ele tem aí 2.4 bilhões de páginas, reparem aqui que ele tem comprimido quase 90 terabytes, então façam as contas aí, imaginem quanto pesariam 18 anos de dados, tá, é muita, muita, muita informação, é muito dado, mas claro, a gente tá falando de todo o conhecimento humano, e a gente quer que essas inteligências artificiais tenham acesso a isso, e esse outro conjunto de dados aqui seria o FineWeb, que seria uma versão mais limpa do Common Crawl, e esse aqui seria um ótimo ponto de partida se você quisesse implementar a sua LLM daí, então eles até explicam nesse artigo aqui que o FineWeb, por exemplo, contém aí 15 trilhões de tokens, 44 terabytes de espaço em disco, que é muita coisa, mas ainda assim ele é muito, muito, muito menor do que o Common Crawl, que tem tudo, e nessa imagem aqui eles explicaram um pouquinho da receita que eles utilizaram pra poder gerar esse conjunto de dados aqui, porque o que a gente quer pra poder iniciar o treinamento de uma rede neural como um chat EPT da vida?

**[02:28]** Idealmente, a gente gostaria de ter uma sequência unidimensional, imagine a gente começar a fazer um texto gigantesco e nunca mais parar, que contém toda a internet, tudo embaixo do outro, aqui eu tenho um pequeno parágrafo sobre um assunto específico, mas imaginem que fosse possível a gente colocar um texto que vá do início ao fim, por sei lá, 10 milhões de páginas, não sei o tamanho disso, falando sobre todos os assuntos, tecnologia, medicina, direito, programação, tudo que o ser humano sabe, organizado aqui em uma sequência de caracteres unidimensional, este é o ponto de partida, e pra atingir isso, o que o FineWeb faz? Ele primeiramente começa utilizando o URL filtering, que seria remover alguns sites que contêm assuntos sensíveis e que eles não querem que estejam nesse conjunto de dados aqui, porque não é qualquer texto que a gente quer colocar aqui, a gente quer colocar aqui textos de alta qualidade e que a nossa inteligência artificial não fique replicando assuntos sensíveis, então para isso existem sites como esse, que mantém blacklists, cortando uma série de URLs contendo, sei lá, sites adultos de pornografia, sites que contêm temas de agressividade, críticas religiosas, todos esses temas aqui são removidos da lista.

**[03:34]** Segundo lugar, a gente vai pegar todos os sites que sobraram e fazer o que a gente chama de text extraction. Por quê? Porque se vocês apertarem o botão direito aqui no navegador de vocês e pedirem para ele visualizar o código-fonte, ou clicar em inspecionar, vocês vão ver que todo site, na verdade, ele é uma mistura de texto, a informação relevante que a gente tem ali, mas uma série de código, tag e html, que formata isso para a gente, e isso aqui não é relevante para o modelo, a gente adicionaria muito lixo no processo de treinamento, eu quero simplesmente a cadeia de textos, o texto puro em si. Então, nessa segunda etapa aqui de text extraction, a gente tira as tags html e mantém apenas o texto. Existe aqui uma terceira etapa mais importante, que seria de filtro de língua, então eu poderia tirar do processo de treinamento línguas que não me interessam, por exemplo, se eu quiser montar um modelo que seja específico em português, eu vou pegar toda a internet, limpar a blacklist e pegar só textos que estejam nessa língua específica, só no português ou só no inglês e assim por diante.

**[04:29]** Aqui a gente tem uma série de outros filtros que são menos relevantes, e por fim a gente chegaria nessa última aqui, que seria a remoção de dados privados de pessoas, se eu de repente encontrar endereços de algumas pessoas, CPFs, dados bancários, coisas assim, a gente quer tirar também. E ao passar por todas essas etapas, a gente teria um conjunto de dados como esse aqui. Aqui eu tenho um exemplo de um pedacinho do FineWeb, contendo aqui essas sequências de caracteres, que eu poderia juntar todas elas e criar uma longa sequência de cadeia que eu vou utilizar para treinar o meu modelo. Então de maneira resumida, imaginem que o nosso objetivo é criar simplesmente um arquivo de texto gigantesco aqui, com sei lá quantos terabytes, mil terabytes, contendo apenas texto que seja útil para o modelo. Esse é o ponto de partida do treinamento das LLMs.

---

← [Transformers e LLMs](../m01-conhecendo-as-llms/as19-m01-a02-transformers-e-llms.md) · [Segunda etapa – Tokenização](../m02-como-treinar-uma-llm/as19-m02-a02-segunda-etapa-tokenizacao.md) →
