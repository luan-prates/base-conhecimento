---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Clareza e Especificidade"
aula: 3
titulo: "Persona, Público e Exemplos"
duracao: "08:05"
status: transcrita
conteudo_id: 800
video_id: "5ba15d6d-c003-4eb0-8dda-967743b913e8"
temas: []
---

# Persona, Público e Exemplos

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Clareza e Especificidade](as23-m02-clareza-e-especificidade.md)

← [Elementos de um Prompt](../m02-clareza-e-especificidade/as23-m02-a02-elementos-de-um-prompt.md) · [Delimitadores e Saídas Estruturadas](../m02-clareza-e-especificidade/as23-m02-a04-delimitadores-e-saidas-estruturadas.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula do nosso curso. Nessa aula a gente vai ver um pouco sobre Persona, Público e Exemplos. São elementos que a gente pode utilizar para refinar, para melhorar a qualidade do nosso contexto. Vou explicar aqui rapidinho o que é cada um. É algo bem simples, mas muito poderoso também. Bom, como a gente já falou, um contexto adequado vai definir muito se a gente vai ter uma resposta qualificada para o nosso caso, para a nossa pessoa, para o nosso objetivo fim, realmente para o nosso escopo. Então, o contexto serve para isso, ele dá clareza ao prompt. Um elemento importante é a persona. O que é a persona? Digamos que eu queira que escreva como exemplo aqui. Escreva uma curta história de magia. Eu posso simplesmente escrever isso para o prompt e ele vai dar uma resposta super generalista. A linguagem não vai ser adequada a ninguém, a linguagem não vai ter nenhuma característica especial, vai ser realmente uma linguagem assim, parece aquela coisa sensual, sabe?

**[01:14]** Porque foi feito basicamente por ninguém. Não está definindo uma persona, como se alguém estivesse falando através daquele modelo. Então, aqui eu dou um exemplo de persona. Escreva uma história curta de magia no estilo de J.K. Rowling, que é a escritora do Harry Potter. Aí sim ele vai dar uma resposta que vai ter um mansal, que vai ter umas características específicas, que não vai ser aquela coisa super generalista que a gente percebe, nota de cara, que é feita por o chat APT, por um modelo de LLM. Por quê? Porque a gente está adicionando uma persona, como se a gente falasse através dessa persona, como se o modelo falasse através dessa persona. O modelo ele se comporta como se fosse essa persona que a gente indicou. Outro exemplo, escreva um poema ao estilo de um poeta brasileiro do romantismo. Então a gente já sabe como a gente quer que o nosso poema seja escrito. A gente já sabe o estilo que a gente quer que ele seja escrito. Então a gente já passa isso para o prompt.

**[02:14]** Então a persona não precisa necessariamente ser alguém específico, uma personalidade. Não, pode ser um estilo de escrita. Outro exemplo, a gente pode criar essa persona. Então, como eu falei anteriormente, não precisa ser uma pessoa real, uma pessoa que existe. A gente pode dizer o que elementa essa persona para defini-la. Isso a gente utilizou na nossa aula anterior, quando a gente criou um contexto. Eu sou um assessor financeiro de pessoas jovens com alta realidade de idade, com baixo poder aquisitivo, ajuda-as a desenvolver a educação financeira. Isso aí a gente está definindo a nossa persona. Está definindo a pessoa que está falando através do modelo. E a gente poderia definir estilos de fala, a gente poderia definir diversas coisas através da pessoa. É que a gente adiciona muito sobre quem nós somos e como a gente quer que o modelo fale. Além da persona, a gente pode utilizar o público também.

**[03:08]** Ou a gente pode usar o público, ou a gente pode usar a persona, ou a gente pode utilizar um pouco da mistura dos dois. Então, escreva uma história simples de magia para crianças que têm medo do escuro. Agora eu estou direcionando. Não é uma história de magia qualquer, qualquer aspecto. Não, eu quero me comunicar com um público. Então, eu coloco esse público lá no prompt, no contexto do prompt. Então, crianças que têm medo do escuro. Este é o meu público que eu estou tentando atingir. E aí, eu poderia ser um público de uma marca. Se a gente entende bem os públicos de marcas, isso aqui se torna muito eficiente. Conforme maior a gente tem o entendimento, digamos que eu queira criar um post de blog.

**[03:54]** E eu entendo o público ao qual eu estou me direcionando, eu posso colocar explicitamente no contexto. Você está falando com este público. Este público gosta de tal coisa, tal coisa. O público não gosta desse outro tipo de coisa. Ele gosta de ser chamado na primeira pessoa, na segunda pessoa, na terceira pessoa. A gente pode ir adicionando várias informações sobre esse público de forma que a resposta do nosso modelo seja muito mais certeira. Então, a gente vai lá e atinge o nosso objetivo de fato. Desenvolva um plano de aula sobre relatividade para alunos estudando para vestibular. Aqui fica muito claro o público. Alunos estudando para o vestibular. É completamente diferente se eu falasse alunos da quinta série. E só por adicionar esse público, o modelo já entende automaticamente a forma que eu me comunico, para quem eu me comunico, tipos de exemplos que eu posso dar, o grau de dificuldade da minha fala, etc.

**[04:50]** Só por eu mostrar e evidenciar o público lá dentro do prompt, dentro do contexto do prompt. O outro elemento, a gente falou de persona, público, outro elemento que eu queria falar para vocês é exemplos. Outra possibilidade, que não exige que eu defina uma persona, é eu passar uma forma de comunicação desta persona. Então, ao invés de eu falar assim, ah, eu defini a persona, ela se comunica de tal forma, ela fala de uma forma mais rigorosa, mais fechadona. Ou ela fala de uma forma mais aberta, ela é mais engraçada. Eu posso mostrar um exemplo de comunicação, de como essa persona se comunica e pedir para o modelo imitar esse estilo de comunicação. Que é o que eu dou aqui, tem um exemplo sobre exemplos. Fica aí, é um exemploception.

**[05:37]** Entendeu, entendeu. Aqui está um exemplo do meu estilo de escrita de e-mails. Eu mandei aqui assim, fala meu amigo, como estamos? O que você acha de marcarmos um dia para conversar? Tamo junto, abraço! E agora eu dei uma instrução para ele. Imitando o estilo do e-mail anterior, crie um novo e-mail para realizar a ação a seguir. Essa é a instrução. E agora o dado de entrada. Marcar uma conversa no bar do Antônio às 20h e avisar que você convidou o Pedro também. E vamos ver se vai funcionar isso aqui, vamos fazer um teste ao vivo, porque sabe fazer ao vivo, né. Vamos ver se vai funcionar, se ele vai conseguir imitar meu estilo de escrita a partir de um exemplo. Então vamos lá, vou utilizar aqui a interface do chat apt mesmo. Copiei o e-mail, copiei o prompt que a gente tinha desenvolvido e vamos ver como é que vai ser a resposta dele.

**[06:30]** E aí parceiro, beleza, firmeza por aí? Estava pensando que tal a gente dar um pulo no bar do Antônio amanhã às 20h. A ideia é trocar uma ideia, dar umas risadas, relaxar um pouco. Já convidei o Pedro também, então vai ser massa demais. Espero que você possa colar lá para a gente bater aquele papo descontraído. Tamo junto meu chapa, se pintar algum imprevisto me dá um toque, abração. Vocês podem ver que ele copiou esse estilo informal de comunicação, né. E eu dando apenas um exemplo para ele. Eu poderia dar múltiplos exemplos aqui, poderia dar instruções mais específicas, poderia, além do exemplo, também definir uma persona, também definir um público. E como eu falei, o fato de eu usar persona não quer dizer que eu não precise usar público. Às vezes eu preciso usar os dois, às vezes eu preciso usar um, às vezes eu preciso usar o outro.

**[07:16]** Eu posso usar público, persona e exemplos. Eu posso combinar todas essas ferramentas que a gente está aprendendo aqui de forma a construir cada vez prompts melhores. E aí vocês vão tendo cada vez mais um entendimento de qual ferramenta vocês vão utilizar em cada momento. Às vezes é muito mais simples usar simplesmente um exemplo. Às vezes é mais simples definir a persona. Às vezes quando eu estou com o público muito em mente, eu já vou lá e escrevo o público porque é mais fácil, já é o que eu sei agora. Eu tenho informações sobre o público, então não tem porquê eu utilizar e ter respostas melhores. Não tem porquê não. Fica aí então mais três ferramentas para vocês utilizarem. Essas três ferramentas vão auxiliá-los a criar contextos melhores. Nos vemos na próxima aula e muito obrigado pela atenção de vocês.

---

← [Elementos de um Prompt](../m02-clareza-e-especificidade/as23-m02-a02-elementos-de-um-prompt.md) · [Delimitadores e Saídas Estruturadas](../m02-clareza-e-especificidade/as23-m02-a04-delimitadores-e-saidas-estruturadas.md) →
