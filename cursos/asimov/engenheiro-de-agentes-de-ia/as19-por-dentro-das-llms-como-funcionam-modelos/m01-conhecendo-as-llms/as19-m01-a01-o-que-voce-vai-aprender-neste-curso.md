---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Conhecendo as LLMs"
aula: 1
titulo: "O que você vai aprender neste curso?"
duracao: "03:11"
status: transcrita
conteudo_id: 65436
video_id: "1dc997e0-3971-4829-a02b-bdcc910a53cc"
temas: []
---

# O que você vai aprender neste curso?

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Conhecendo as LLMs](as19-m01-conhecendo-as-llms.md)

[Transformers e LLMs](../m01-conhecendo-as-llms/as19-m01-a02-transformers-e-llms.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** Oi, pessoal! Sejam bem-vindos ao curso Por Dentro das LLMs. Como funcionam os modelos como o chat e o EPT? E é nesse curso que a gente vai explorar um pouco sobre como é que se dá a cognição dessas inteligências artificiais que a gente usa tanto hoje em dia, seja o chat e o EPT, o Cloud e o MNI. O que está acontecendo toda vez que eu coloco uma pergunta aqui? Como é que ele é capaz de gerar os textos dessa forma e responder bem uma gama tão variada de assuntos, desde conhecimento de séries, como eu coloquei aqui, mas também programação. Consegue me dar uma explicação super técnica sobre qualquer assunto? No caso aqui eu estou falando sobre raquetes de tênis. E vai ficar claro para vocês como que elas fazem isso, como que elas pensam, como é a cognição desses modelos. Existe uma consciência aqui. E para explicar tudo isso, nesse curso eu vou desenvolver com vocês uma intuição sobre como se deu todo o processo de treinamento de uma rede neural.

**[00:46]** A primeira etapa, que a gente chama de pre-training, onde ele simplesmente observa todos os dados da internet e aprende com ela. A segunda etapa do supervised fine-tuning, onde a gente é capaz de dar para o modelo uma certa personalidade. E a terceira etapa de reinforcement learning, onde o modelo melhora suas capacidades de cálculos. Tudo isso vocês vão aprender nesse curso aqui. E quem já é aluno mais antigo da Trilha talvez se surpreenda um pouco, porque esse curso aqui antes não era assim. O nosso curso introdutório da Trilha IA, ele se chamava Fundamentos da Inteligência Artificial. Ele falava lá sobre machine learning, sobre algoritmos. Só que recentemente eu me deparei com essa grande aula aqui, publicada no YouTube de maneira gratuita, inclusive, do Andrew Karpathy, que, caso vocês não conheçam o Andrew, ele é um cientista da computação, um dos fundadores da OpenAI. E ele lançou um material chamado Deep Dive into LLMs, Like, Chat e APT, onde ele explica toda essa intuição por trás de como esse modelo funciona.

**[01:38]** E ao ver essa aula, eu percebi que esse conteúdo aqui, traduzido e adaptado para as necessidades da Asimov Academy, teria muito mais valor para vocês, que querem aprender a construir agentes, querem aprender a desenvolver sistemas de inteligência artificial, do que o conteúdo que a gente tinha antes na plataforma. É por isso que eu estou atualizando ele. Esse curso que eu vou dar para vocês aqui, ele é muito inspirado nessa aula, mas eu percebi que, mesmo assim, o Andrew ainda usa termos um pouco técnicos que pode ser um pouco difícil de vocês conseguirem compreender. Por isso eu decidi fazer uma tradução para o Brasil e tornar aqui a linguagem o mais acessível e simples que eu conseguir, para que todos vocês consigam compreender, independente do conhecimento técnico prévio que vocês tenham sobre inteligência artificial, sobre matemática. Vocês vão sair daqui com uma boa intuição e eu garanto que, por compreender como os modelos funcionam por debaixo dos panos, automaticamente vocês vão ser capazes de usar melhor o ChartGPT, usar melhor a Gemini, Cloud ou qualquer IA que vocês usem e construir agentes muito, muito, muito mais precisos.

**[02:40]** E uma coisa é que, por mais que esse curso aqui seja teórico, eu acho que ele é o mais importante de toda a trilha de aplicações IA, porque ele vai dar para vocês uma base não só para construir bons agentes, sabendo como funcionam esses modelos de linguagem que vocês vão utilizar, mas ao dominar tudo que eu vou apresentar, vocês também se tornam melhores usuários de inteligência artificial, porque tem dicas extremamente valiosas aqui sobre construção de prompts que são baseadas na forma como os modelos pensam. Então é isso, eu espero que eu possa ter convencido vocês da importância desse curso aqui e bora lá.

---

[Transformers e LLMs](../m01-conhecendo-as-llms/as19-m01-a02-transformers-e-llms.md) →
