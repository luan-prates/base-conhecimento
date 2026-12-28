---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente Conhece Tudo Sobre Seu Negócio"
modulo: "Curso Completo"
aula: 4
titulo: "Exemplos no prompt"
duracao: "11:38"
status: transcrita
conteudo_id: 96652
video_id: "69281e9c-677e-4073-ae23-ccbac9954273"
temas: []
---

# Exemplos no prompt

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente Conhece Tudo Sobre Seu Negócio](../as11-seu-agente-conhece-tudo-sobre-seu-negocio.md) › [Curso Completo](as11-m01-curso-completo.md)

← [O agente lendo a planilha de FAQ](../m01-curso-completo/as11-m01-a03-o-agente-lendo-a-planilha-de-faq.md) · [Handoff: passando a vez para um humano](../m01-curso-completo/as11-m01-a05-handoff-passando-a-vez-para-um-humano.md) →

Material: <https://drive.google.com/file/d/1cjJdXlTlYom6vVaCGgGNc_EZvdOplN1P/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal! Seja muito bem-vindos, então, ao número 4 aqui desse curso. Na aula passada, a Duda passou a responder de acordo com a planilha que o responsável sobre ela alterou os valores nela, e em até um minuto após as alterações feitas durante a planilha, ela já responde com as atualizações que foram feitas lá. Só que eu fechei a aula com um pequeno problema, na qual a gente vai evoluir aqui nessa aula. Ela acerta as informações corretas de acordo com a planilha, mas parece que ela está lendo a planilha um pouco em voz alta. E acertar a informação não é a mesma coisa que atender bem. Então, agora, nessa aula, a gente vai entender um pouco como funciona a questão dos prompts que a gente utiliza hoje e as metodologias existentes no mercado para IAs de atendimento.

**[00:51]** Repara, acompanha aqui comigo essa aula nos exemplos do prompt. O prompt da Duda, hoje, quase tudo é regra. Então, ele é baseado em identidade, o tom, o formato e os limites. Então, a identidade é quem ela é e onde ela trabalha. O tom é descontraído e próximo, mais ou menos assim estou resumindo. O formato é curto, responde uma pergunta só, e ela tem limites, que é o que ela não pode fazer. E cada resposta chega junto com o FAQ da planilha e a data de hoje para ela se situar. E hoje, por exemplo, é dia 24 de novembro, que é o dia que eu estou gravando essa aula. Só que hoje a gente tem os exemplos de respostas vazios.

**[01:37]** Basicamente, a regra vai dizer o que fazer. A regra e o exemplo vão mostrar como ela vai falar. Vou dar dois exemplos aqui da diferença de regra e exemplo. Então, aqui, a regra, você é descontraída e próxima, como uma tenente de barbearia de bairro. Isso é uma regra. E aí, a gente tem um exemplo dentro do prompt que se chama, aqui, por exemplo, boa tarde, boa tarde, você quer marcar um horário ou tirar alguma dúvida? Repare que ela foi mais pessoal assim na resposta. E essa técnica que ela está utilizando hoje, antes dessa aula, se chama zero shot, que é, basicamente, um prompt só com regras e não com exemplos. Provavelmente, você já ouviu falar nessas nomenclaturas de frameworks ou técnicas de escritas de prompt.

**[02:28]** Então, resumidamente, o zero shot é aquele prompt que você só escreve com regras. E aí, a gente vai partir hoje para o que eu acho, hoje, a melhor técnica do mercado na construção de prompts para IAS de atendimento, que é a field shot. Como que funciona? As regras e poucos exemplos. Por quê? Porque, além de você ter as regras de atendimento, você também coloca exemplos para ela seguir na hora de responder o seu cliente. Então, basicamente, é isso, por enquanto, é esse conceito que eu queria apresentar para vocês. E agora, a gente vai para a prática dessa aula, que é lá na planilha. Eu fiz algumas modificações nela para a gente ver como que está funcionando. Eu vou pedir aqui para o meu Cloud Code rodar, que o agente roda o agente no terminal.

**[03:18]** E a gente vai dar uma olhada aqui na planilha que a gente utilizou. E eu quero te mostrar algumas pequenas modificações que eu fiz antes de a gente partir para os testes. Então, repara que aqui dentro da minha planilha, antes eu tinha os preços só como valores separados. E aí, aqui dentro da planilha, eu fiz modificações, por exemplo, como eu quero que ela se comporte na hora de responder. Então, aqui é o corte masculino, quanto custa? Então, ela responde, o corte masculino custa 50. Então, isso é uma instrução que eu coloco aqui dentro. Lembra que eu expliquei para vocês que existe o zero shot e o few shots. Então, eu uso a parte da planilha como os exemplos que vão serem utilizados de respostas.

**[04:05]** Isso se torna muito mais prático de fazer alterações em como eu quero que ela responda os meus clientes. Repare aqui algumas alterações que eu fiz. Se vocês quiserem pausar o vídeo para verem alguns exemplos aqui, para dar uma olhada, é isso. E aí, agora a gente vai para o nosso agente de fato. Deixa eu abrir aqui o Cloud Code e aí aqui eu vou botar Olá. Então, ele me respondeu aqui, bom dia, em quem posso ajudá-lo? Ele já me retrouxe aqui, tokens de entrada, tokens de saída. Então, eu vou botar aqui, queria saber o valor do corte. Respondeu exatamente como escrevi na planilha, o corte masculino custa 50. Aí, eu vou perguntar aqui, e a barba? A barba completa custa 40. Qual o endereço de vocês?

**[04:53]** Repara, tudo certo, porém nada vendido, porque ela não convida para marcar, ela não puxa o cliente para o próximo passo e também abre como posso ajudá-lo, que parece, enfim, parece um atendente de telemarketing ou algo do tipo. Esse aqui é o antes dessa aula e como ela se situa hoje, realmente está respondendo com base na planilha, do jeito que a gente espera, porém a gente precisa dar um tom a mais de sofisticação e atendimento humanizado para ela. E aí, como que a gente vai fazer isso? A gente vai abrir o prompt, então eu vou vir aqui nos meus arquivos, nos prompts, e aí aqui a gente vai dar uma olhada. Deixa eu abrir aqui, então é legal vocês se situarem aqui dessa forma.

**[05:38]** Do lado esquerdo vai ter o prompt de vocês, os arquivos do projeto, do lado direito o chat e no meio o chat do cloud, daí vocês conseguem se organizar melhor. Repara que aqui eu tenho identidade, tom, formato e limites, mas a gente não tem um objetivo. Então, a primeira coisa que a gente tem que fazer é dar um objetivo para a Duda. Qual que é o objetivo desse atendimento? A gente tem que parar para pensar sobre isso. Toda a empresa, todo o vendedor, ele tem um objetivo. Ele tem que concentrar a venda daquele produto ou ele tem que reter aquele cliente após a venda. E tudo isso a gente tem que entender a partir do pressuposto que a IA de atendimento é um funcionário totalmente novo na nossa empresa. E se a gente não instruir e não passar para ele o que ele tem que fazer?

**[06:26]** Que é o system prompt e as steps de atendimento, ele não vai saber o que fazer. Como que a gente vai fazer isso? No teu material didático vai estar esse prompt, na qual você já vai colar ele aqui. E aí vai ver aqui, a Duda responde certo, mas é passivo e formal. Responde, para, ajusta o system prompt e assim não mexe mais nada. Então, troca a seção de identidade por essa, identidade e objetivo, porque ela precisa de um objetivo. Então, você vai ver aqui que ela tem identidade e objetivo. Então, é isso que a gente vai passar para a Duda. A gente vai passar um objetivo desse atendimento e também vai passar em como ela conduzir a conversa. E aí, você vai ver que ele já vai fazer alterações aqui. Então, aqui, como você pode ver, ela já mudou aqui. Agora, a gente tem o identidade e objetivo.

**[07:12]** Ela tem um como conduzir a conversa, ela tem o informar. Então, responde com o dado do FAQ, curto e no teu jeito, sem copiar a frase da planilha. Convidar, termina com o próximo passo. Porém, isso é muito importante, porque, às vezes, ela pode ser repetitiva. E aí, aqui, a gente tem o formato com alguns exemplos ruins, na qual a gente vai modificar aqui. Aí, o que a gente vai fazer agora? Vou pedir para rodar de novo, roda a gente no terminal de novo. E aí, a gente já vai começar mais uma rodadinha de teste aqui, rapidinho. Vou mandar aqui, olá. Ela respondeu, bom dia, gostei. Sou a Duda, da Badeberia Navalha. Não sei se eu gostei, gostaria de fazer... Tá, vou relevar. Então, vou lá e vou responder ela aqui. Quero saber o valor do corte de cabelo.

**[07:58]** Tá, beleza. Se quiser, incluir a barba. Então, repara que ela convida para marcar, como vocês podem ver, mas o convite ainda sai um pouco igual, né? Então, aí, a gente tem esse prompt, na qual a gente vai colocar os exemplos dentro do prompt que vão vir do FAQ. Então, exemplo, olá. Como que eu vou responder? Boa tarde. Vou botar aqui. Aí, você pode ir alterando. Bem-vindo. Então, eu coloquei aqui, exemplos de conversa, na qual a gente pode utilizar. E aí, agora, o que a gente vai ver? A gente rodou esse segundo prompt, que vai estar no seu material didático. A gente, agora, tem exemplos aqui de conversa. Aqui, por exemplo, olá. Boa tarde, queria saber o valor do corte. Duda, corte masculino sai. Se quiser, aproveitar e fazer a barba junto. Legal, a equipe confirma o horário contigo pelo WhatsApp.

**[08:43]** Tudo isso aqui, tu pode alterar de acordo com a tua necessidade e como tu quer que ela utilize na hora de fazer esse atendimento, tá? Fácil, sim, e rápido. Fase progressiva. Isso aqui, eu vou mudar. E aí, agora, o que a gente vai fazer? A gente vai testar a Duda na prática, na VPS. Então, eu vou botar aqui, sobe a Duda na VPS. Com tudo o que precisa, vamos anotar ali o CloudMD. E aí, a gente já vai testá-la na VPS e eu retorno já, já com ela subindo. Então, pessoal, para finalizar aqui a aula, a gente vai testar com as mudanças que a gente aplicou aqui nessa aula e vamos ver aqui na prática como ela está respondendo. Então, ela já respondeu aqui, ó. Ela não falou ali, boa tarde, mas eu tirei essa parte do prompt, vamos ver. Tá, mas aí tem um detalhe. Provavelmente, pode acontecer de vocês fazerem testes e ela não responder da maneira como vocês querem de primeira, porque ela já tem o histórico, entendeu?

**[09:38]** E aí, claro que ela não vai falar bom dia, boa tarde, boa noite para a pessoa, né? Como vocês podem ver aqui, por exemplo, olá, eu pedi agora para ela limpar o histórico, então, peçam para pagar isso, ó, bom dia. Então, ok, me conta, qual serviço está procurando, que eu já te passo as informações. Legal, bacana, direto ao ponto. Então, já melhorou bastante no tom interpessoal. curso sobre um agente construído com Claude Code curso sobre um agente construido com Claude Code curso sobre um agente construído com Claude Code ...

**[11:17]** .... ... .... . ...

---

← [O agente lendo a planilha de FAQ](../m01-curso-completo/as11-m01-a03-o-agente-lendo-a-planilha-de-faq.md) · [Handoff: passando a vez para um humano](../m01-curso-completo/as11-m01-a05-handoff-passando-a-vez-para-um-humano.md) →
