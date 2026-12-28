---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Aprimorando uma LLM"
aula: 2
titulo: "Modelos precisam de tokens para pensar"
duracao: "05:02"
status: transcrita
conteudo_id: 65448
video_id: "408bc408-d525-4415-9b86-35ba76bac8e1"
temas: []
---

# Modelos precisam de tokens para pensar

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Aprimorando uma LLM](as19-m03-aprimorando-uma-llm.md)

← [Lidando com Alucinações e usando Ferramentas](../m03-aprimorando-uma-llm/as19-m03-a01-lidando-com-alucinacoes-e-usando-ferramentas.md) · [Quiz 2](../m03-aprimorando-uma-llm/as19-m03-a03-quiz-2.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** E essa aqui é uma das aulas, é a aula que eu acho mais legal, que mais abriu a minha mente, pelo menos por dentro das LLMs. Eu vou até utilizar um trecho do vídeo do Andrew, que ele chamou modelos precisam de tokens para pensar. E isso aqui é muito interessante da gente refletir, porque compreender isso aqui vai melhorar em muito a capacidade de vocês criarem melhores prompts e utilizarem os modelos de maneira mais precisa, como também vão entender bem por que se fez necessário ainda adicionar uma terceira etapa de treinamento chamado Reinforcement Learning, e que isso aqui melhorou em muitas capacidades os modelos de resolverem problemas tecnicamente mais complexos, de matemática, de cálculo, de programação. E tudo isso começa com modelos precisam de tokens para pensar. E eu vou começar com vocês aqui, quero que vocês façam um exercício mental.

**[00:48]** Olhem esse prompt, olhem esse problema, eu vou traduzir para vocês, que é Emily compra três maçãs e duas laranjas. Cada laranja custa R$2,00. O total de custo das frutas foi R$13,00, dólares aqui. Qual o total de custo das maçãs? E o que eu quero que vocês respondam? Não quero que vocês façam essa conta aqui, não é sobre isso. Eu quero que vocês me digam qual resposta do assistente é melhor do que outra. Qual assistente aqui teve uma resposta melhor que tem mais chance dele mesmo acertar? Essa primeira resposta aqui, ele disse, a resposta é 3. Isso é porque duas laranjas são 2, duas laranjas de 2 são 4, três maçãs custam 9, então cada maçã seria 9 dividido por 3, que dá 3.

**[01:34]** Essa seria a primeira possível resposta do assistente. E essa segunda resposta aqui, ele diz, o total de custo das laranjas é 4 dólares, 13 menos 4 é igual a 9. O custo de três maçãs é 9, 9 dividido por 3 é 13, então cada maçã custa 3, a resposta é 3. Pensem um pouquinho, pausem esse vídeo e me digam, o que é melhor que o modelo responda? Isto ou isto? Do ponto de vista de acertar a resposta. Qual que ele tem maior probabilidade de acertar a resposta? Então quem chutou aí, quem conseguiu concluir por conta própria que esta resposta aqui é melhor do que esta, parabéns, vocês acertaram. E por quê? Para os que não conseguiram compreender isso. Por que essa aqui é melhor do que essa?

**[02:21]** Porque lembrem que os modelos operam da esquerda para a direita, eles são autoregressivos, eles vão vendo token atrás de token e geram pedacinhos de resposta atrás de pedacinhos de resposta. Então toda pergunta, todo problema está sendo construído aqui, um pedacinho por vez. Quando a gente chega aqui, ele vai emitir lá o IMStart, Assistant, IMSap e começou a produzir a resposta. A resposta é, e ficou aqui um token para ser produzido. Esse token aqui, da forma como ele construiu, ele não tem nada aqui que ajude ele a concluir que a resposta correta é 3, porque ele só viu daqui até aqui. É todo problema e aqui ele teria que emitir um único token com a resposta completa do início ao fim.

**[03:08]** E aqui ele está dando uma explicação sobre essa resposta aqui. Mesmo que o modelo tenha acertado a resposta, fazer dessa forma é muito mais difícil para ele, porque fica muita responsabilidade para um único token, que é esse token de resposta aqui. Agora reparem isso aqui. O custo total das laranjas é 4. 13 menos 4 é igual a 9. O custo de 3 maçãs é 9. 9 dividido por 3 é igual a 3. Então ele fez todo o cálculo antes, ele foi emitindo uma série de tokens que de certa forma dão todo o raciocínio para ele antes aqui, todo esse raciocínio foi construído antes, para que no fim ele venha com essa frase. A resposta é 3. Tudo isso aqui que antecedeu ajuda ele a chegar na hora do contexto, tem uma série de elementos aqui que adicionado ao contexto permite que ele chegue na resposta correta com muito mais precisão.

**[04:02]** Então analisando isso eu quero que vocês tirem uma lição. Em primeiro lugar, sempre que vocês forem montar algum prompt que não é simples de ser resolvido, peçam para o modelo, escreva um leve raciocínio ou um leve parágrafo que elucide suas ideias. Pense um pouquinho antes de responder. Essa aqui é uma das técnicas de engenharia de prompt mais simples que vocês podem utilizar e que melhora muito as respostas, principalmente quando a gente está lidando com problemas mais complexos, mas isso aqui também embasa a necessidade da próxima etapa de treinamento que a gente vai implementar aqui, que seria reinforcement learning, que seria conseguir ajudar o modelo a decidir que ordens de respostas são melhores para outras, principalmente quando ele está lidando com problemas de natureza mais lógica, mais técnica, como cálculos, como programação, como dúvidas de ciência, de tecnologia no geral.

**[04:50]** A ordem dos fatores ali importa para o modelo, porque por mais que ele tenha visto muito conhecimento na internet, se ele não responder de uma ordem correta, ele vai se prejudicar e não vai conseguir responder corretamente.

---

← [Lidando com Alucinações e usando Ferramentas](../m03-aprimorando-uma-llm/as19-m03-a01-lidando-com-alucinacoes-e-usando-ferramentas.md) · [Quiz 2](../m03-aprimorando-uma-llm/as19-m03-a03-quiz-2.md) →
