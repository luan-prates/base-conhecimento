---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Conhecendo as LLMs"
aula: 2
titulo: "Transformers e LLMs"
duracao: "02:49"
status: transcrita
conteudo_id: 65438
video_id: "fdffbf00-9113-4a29-b0d2-b67ece1b554a"
temas: []
---

# Transformers e LLMs

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Conhecendo as LLMs](as19-m01-conhecendo-as-llms.md)

← [O que você vai aprender neste curso?](../m01-conhecendo-as-llms/as19-m01-a01-o-que-voce-vai-aprender-neste-curso.md) · [Primeira etapa – Processar toda a internet](../m02-como-treinar-uma-llm/as19-m02-a01-primeira-etapa-processar-toda-a-internet.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** A pergunta mais importante que a gente quer responder ao longo de todo esse curso é o que está acontecendo por debaixo dos panos toda vez que a gente coloca alguma pergunta aqui no chat ept? Como é que ele faz para gerar essa cadeia de texto? E a melhor forma que eu encontrei para tentar responder isso é tentando responder antes uma outra pergunta, que é como que esse modelo foi construído? Então, vocês vão perceber que esse curso aqui fala muito sobre todo esse processo de construção das LLMs. O que são os Large Language Models? Como é que eles foram concebidos? E galera, o chat ept, o Cloud Gemini ou qualquer outra inteligência artificial que vocês utilizem no dia a dia que tem essa capacidade de perguntas e respostas, que a gente consiga conversar com o modelo, elas fazem parte de uma categoria de modelos de inteligência artificial do que a gente chama de NLP, que seria Natural Language Processing.

**[00:51]** Então, todo pesquisador que trabalha na área de NLP, ele está tentando desenvolver algum sistema capaz de poder sintetizar a forma como a nossa língua, a nossa comunicação humana, ela se dá. E todos esses modelos modernos que a gente tanto usa hoje em dia, que pegaram tanta popularidade, eles são fortemente dependentes de um trabalho, que é este artigo que eu estou apresentando para vocês aqui, chamado Attention Is All You Need, que foi apresentado pelo time do Google Brain em 2017, então já vão fazer aí quase 10 anos. E nesse trabalho aqui, eles propuseram uma arquitetura de redes neurais, que eu vou explicar com calma o que seria uma rede neural daqui a pouquinho. E essa arquitetura aqui, que levou o nome de Transformer, na época ela foi revolucionária, porque ela conseguiu obter resultados muito superiores à tecnologia que era mais utilizada, que eram as chamadas RNNs, Recurrent Neural Networks.

**[01:42]** E foi a partir desse trabalho, dessa arquitetura aqui implementada, que uma série de outros modelos começaram a ser implementados e foram ganhando popularidade. Em 2019, se não me engano, veio um modelo chamado BERT pelo Google. Poucos anos depois, o GPT pela OpenAI, GPT-2, GPT-3. E foi lá em 2022 que foi lançado o ChatGPT, que foi essa aplicação aqui que foi aberta ao público, onde a gente consegue conversar com esses modelos e ter a experiência de um assistente. E aí o resto eu acho que vocês já sabem. ChatGPT-4, Cloud Gemini, uma explosão de modelos e tecnologias e um hype tão grande no assunto. Nesse curso aqui, a gente não vai entrar em detalhes sobre essa arquitetura, o que está acontecendo aqui, mas eu quero apenas que vocês entendam que ela, diferente das arquiteturas anteriores, as propostas matemáticas anteriores que existiam, ela conseguiu representar melhor e conseguiu entender melhor como a nossa linguagem, a nossa comunicação, a forma da gente se expressar em texto funciona.

**[02:38]** E automaticamente, por entender a forma como a gente conversa, esses modelos também acabaram desenvolvendo uma espécie de raciocínio artificial, que é isso que vai embasar os agentes que vocês vão ver daqui a pouco.

---

← [O que você vai aprender neste curso?](../m01-conhecendo-as-llms/as19-m01-a01-o-que-voce-vai-aprender-neste-curso.md) · [Primeira etapa – Processar toda a internet](../m02-como-treinar-uma-llm/as19-m02-a01-primeira-etapa-processar-toda-a-internet.md) →
