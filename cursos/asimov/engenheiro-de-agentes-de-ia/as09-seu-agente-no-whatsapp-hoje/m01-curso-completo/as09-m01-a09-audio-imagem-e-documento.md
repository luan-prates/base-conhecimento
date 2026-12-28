---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente no WhatsApp Hoje"
modulo: "Curso Completo"
aula: 9
titulo: "Áudio, imagem e documento"
duracao: "07:25"
status: transcrita
conteudo_id: 91924
video_id: "deff0318-1331-4398-bd07-7a33e9e5cd34"
temas: []
---

# Áudio, imagem e documento

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente no WhatsApp Hoje](../as09-seu-agente-no-whatsapp-hoje.md) › [Curso Completo](as09-m01-curso-completo.md)

← [O ritmo e o formato do WhatsApp](../m01-curso-completo/as09-m01-a08-o-ritmo-e-o-formato-do-whatsapp.md) · [Recap e o que vem no Curso 2](../m01-curso-completo/as09-m01-a10-recap-e-o-que-vem-no-curso-2.md) →

Material: <https://drive.google.com/file/d/1qsXBNCRZ8S8O9101OFvLf-2tkBkkPg9J/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, então bem-vindos aqui a aula número 9. Na aula passada o teu agente ele conseguiu subir, então, mais um degrau dessa escada. Ele espera pra digitar, ele digita de acordo com o tamanho do texto que ele vai responder, responde em mensagem curta e exatamente do jeito como um bom atendente, pelo menos é o que a gente espera. Só que existe um problema, olha o que acontece, por exemplo, quando um cliente manda áudio. Então, a gente vai testar aqui na prática e ver o que acontece. Vou dar um áudio aqui. Olá, tudo bom? Quero marcar um horário pra sábado. Nada, o agente ele fica mútuo. E no WhatsApp brasileiro, como a gente bem sabe, o áudio é quase metade da conversa em qualquer estabelecimento que tu esteja trabalhando.

**[00:48]** Então, nessa aula, o teu agente ele vai aprender a compreender áudio, imagem e até documento como PDF. Então, o que tu tem que entender? LLMs, elas são modelos de inteligência artificial de texto. Então, tu entendendo isso, tu já entende o princípio de onde a gente vai levar o áudio, a imagem e o PDF ou algum outro arquivo. O que a gente precisa fazer? A gente vai precisar levar todos esses tipos de arquivos pra texto, pra levar pra LLM, entendeu? E aí, a partir daí, por que eu já, em umas aulas anteriores, eu já coloquei a chave da OpenRouter? Por que a OpenRouter, ela é um gateway de múltiplas LLMs, na qual tu vai utilizar tanto pra transcrever o áudio, pra transcrever a imagem, né, que é o que a gente chama de Vision e também pra extrair o conteúdo de um documento.

**[01:39]** Então, a OpenRouter, ela já disponibiliza essas múltiplas LLMs que a gente vai utilizar pra fazer isso. E claro, que lá no Grok, por exemplo, tu também conseguiria trabalhar com o áudio, mas aqui, a gente precisa trabalhar com imagem e documentos. Então, a parte 1, a gente vai mandar o prompt de gerar o áudio. E aí, pra um modelo de áudio, eu vou selecionar o melhor que a gente tem, que é o Whisper. E aí, eu vou colar aqui o meu prompt. Com a gente, ignora áudio, imagem e documento. Vamos começar pelo áudio. Cria o app, barra mídia, responsável por transformar a mídia em texto antes de chegar no agente. Baixe a mídia URL, baixe o arquivo do AHA com o header xAPIKey.

**[02:25]** Função, transcrever áudio. Transcreve com o Whisper da OpenAI, com o parâmetro languagept. Isso é muito importante pra ele conseguir pegar os sotaques que a gente tem na parte da transcrição. Então, vai adicionar o SDK da OpenAI e vai fazer isso. E aí, a gente vai largar esse prompt aqui e já vamos esperar ele me retornar aqui em alguma coisa dessa evolução. O áudio está implementado e testado com o download do Whisper simulado. Não testei com o áudio real, nem com a OpenAI de verdade, porque está vazia. Então, ele está pedindo uma chave da OpenAI, mas eu já vou falar, usa a mesma chave do OpenRouter. Perfeito. Então, o que mudou? Aponta para OpenRouter.

**[03:11]** É isso aí. O que a gente vai fazer? A gente vai dar um CTRL-C aqui do lado pra derrubar o nosso servidor e vamos rodar de novo. Feito isso, ele está rodando. E aí, já vamos testar. Vou mandar aqui. Olá, tudo bem? Eu gostaria de saber se vocês estão abertos hoje. Funcionou. Então, ele entendeu o áudio. E aí, o que você tem que entender? A parte de cobranças, tá? A Whisper, tá? Na OpenRouter, ela cobra por minuto de áudio. Então, áudios de WhatsApp, no geral, vão sair muito barato aí na parte de fazer as transcrições. Como vocês podem ver, funcionou. A transcrição fica de olho. A gente testa isso aí com calma. Mas, como vocês podem ver, essa primeira parte aí já funcionou. E agora, a gente vai poder partir para a imagem. E aí, eu tenho o prompt aqui.

**[03:57]** Vou dar um copy code. Agora, a imagem. No app Media.py, cria a Descrever Imagem, chamando direto o Google Gemini 2.5 Flash. Por que eu escolhi esse em específico, tá pessoal? É um modelo barato. E além de barato, ele é o melhor que a gente tem no mercado hoje para a Vision. Claro que isso eu estou falando hoje, segundo semestre de 2026. Então, talvez, possa ter um melhor aí quando tu estiver vendo esse vídeo. Mas, o que eu recomendo para custo-benefício e que vai conseguir escanear imagens e PDFs, é esse aí. E aí, agora, eu espero um tempinho. E aí, ele está me dizendo aqui. Então, no Buffer, vai ficar aqui. Imagem enviada pelo cliente, descrição, legenda. Quanto fica esse? Legal. Então, o que a gente pode fazer? Vamos usar o Ctrl-C aqui de novo, para derrubar o servidor.

**[04:45]** E aí, vamos rodar o servidor aqui de novo. E aí, a gente vai poder mandar uma imagem. Eu vou mandar um comprovante. Mandei aqui um comprovante Pix, que eu peguei na internet aqui, qualquer, para a gente já testar aqui. Vou confirmar esse pagamento com a equipe e te retorno. Então, repara aqui. Aqui, ele já identificou que era um comprovante Pix e me retornou aqui, perfeitamente. Aqui, a parte 2, a gente já conseguiu fazer. Agora, a gente vai para a parte 3, que é a parte de documento. Perfeito. O que agora eu vou fazer? A mesma coisa. A gente vai rodar agora o servidor. E vamos enviar um documento. Vou testar aqui. Eu devo ter algum PDF aqui, eu acho. Aqui, uma nota fiscal que recebeu. Perfeito.

**[05:30]** Aqui, vamos ver. Ele já vai começar a processar aqui e ver se está tudo certo. E aí, é isso pessoal. E aí, o que a gente vai fazer? Repare que falta a gente colocar a mito no histórico. E outra coisa. Quando eu perguntei a data, ela não sabia o que era hoje, o que era amanhã e nem o que era ontem. Então, é muito importante a gente colocar direto no prompt uma variável de data para ela entender a data de hoje. Porque uma LLM, o nosso código, não tem como saber o que é uma data de hoje se a gente não colocar no projeto do código. Então, aqui, eu vou juntar esses dois códigos que eu tenho para ele já fazer. E também a mídia no histórico. Guardar um resumo curto. E aí, agora, a gente deixa ele trabalhar. Então, ele aplicou aqui as modificações.

**[06:15]** Antes que eu esqueça, eu vou mudar no env. Está muito. 12 segundos de buffer. É muita coisa. Então, eu queria saber se vocês estão abertos hoje. E se vocês têm horário para amanhã. E o valor do corte, eu preciso saber. Porque eu não sei. É a última vez. E vamos esperar. Então, repara que ela já me respondeu que hoje é sábado. Atende. Amanhã domingo estaremos fechados. Legal. Então, recapitulando agora. O teu agente, ele ouve áudio. Ele vê a imagem. Ele lê um documento. Ele não precisou mudar nada. A gente está usando o Whisper para transcrever. Que é um modelo multimodal da Open Router. E o agente, ele responde como sempre respondeu. Porém, agora, com mais esse braço. Que é. Está entendendo áudio, imagem e documento.

**[07:00]** Com isso, teu agente, ele já está completo para esse curso. Na próxima aula, é a última. A gente vai passar ali um pente fino nele. Falar alguns pontos. Recapitular algumas coisas. E aí, eu também já te mostro o que vem no curso 2 dessa trilha. Que é já a evolução desse agente. Eu espero que vocês tenham gostado até aqui. Espero que tenha ficado claro alguns conceitos. E eu te espero, então, na próxima aula. E até lá.

---

← [O ritmo e o formato do WhatsApp](../m01-curso-completo/as09-m01-a08-o-ritmo-e-o-formato-do-whatsapp.md) · [Recap e o que vem no Curso 2](../m01-curso-completo/as09-m01-a10-recap-e-o-que-vem-no-curso-2.md) →
