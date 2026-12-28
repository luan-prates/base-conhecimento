---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para DevOps"
modulo: "Módulo 07"
aula: 1
titulo: "PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-1)"
formato: video
duracao: "06:06"
status: transcrita
video_id: "6a2857da572353b01a6e824c"
temas: []
---

# PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-1)

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para DevOps](../d06-ferramentas-de-ia-para-devops.md) › [Módulo 07](d06-m07.md)

← [O PODER DA IA COM SEGURANÇA NO SLACK/TEAMS (PT-3)](../m06/d06-m06-a03-o-poder-da-ia-com-seguranca-no-slack-teams-pt-3.md) · [PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-2)](../m07/d06-m07-a02-priorizacao-inteligente-de-vulnerabilidades-pt-2.md) →

## Transcrição

**[00:07]** Galera a gente está entrando agora no nosso módulo 7 vamos estar falando 1 pouco mais sobre segurança a gente já falou sobre isso anteriormente, mas vamos entrar na parte de priorização inteligente de vulnerabilidades, basicamente pegar 1 repórter de 1 imagem ali de doc ele tal que a gente descobre que tem algumas vulnerabilidades e como tratar isso da melhor maneira trabalhando com agentes de IA beleza? Então deve sec ops alinhada aí com IA né? Então como trabalhar com scams inteligentes e falsos positivos? Ferramentas tradicionais que são famosas aí pra poder escanear imagens, passar aí visibilidade de vulnerabilidades dentro das nossas imagens e da nossa infra no geral, como Treve e Sneak também geram centenas de alertas que geralmente são Critical ou também né. O problema é que a maioria dessas vulnerabilidades teóricas em bibliotecas, que o seu código ele vai acabar nem executando né então às vezes é 1 biblioteca porque no final a gente nem usa né ou às vezes é 1 dependência numa dependência de 1 dependência né, que a gente chama aí às vezes de fadiga de alerta é o falso positivo. Às vezes aí tem 1 pico num alerta que às vezes ele pode ser 1 alerta relacionado ali às vezes nem só dessa parte de imagem né, mas às vezes por exemplo algo relacionado à latência ou algo relacionado à memória, CPU que a gente acha que a infra está explodindo mas na verdade ela não está, né? Então como ajudar com a IA a trabalhar essa questão do falso positivo a gente já viu 1 pouco né de questão de predição mas como ajudar então nessa parte de alertas de

**[01:50]** segurança também né então a solução de IA né O agente ele vai atuar como especialista de segurança sênior, fazendo essa divisão do que realmente é algo a se preocupar e do que na real é só 1 falso positivo né? Filtrando o que é 1 ruído do que é 1 real risco de 1 exploração aí de 1 hacker e algo assim né? Então a gente vai trabalhar com casos de vulnerabilidade, né de exemplo, que é 1 estudo de caso real, que é a CVE 2024 3 0 9 4. O do XZ né que vai ser inserido propositalmente em 1 biblioteca de compressão, amplamente usada em Linux. A gente fala 1 pouco sobre essa questão de vulnerabilidade dentro de imagens de docker por exemplo. Às vezes o fato de 1 imagem ser muito abaixada não quer dizer que ela é 1 imagem segura, então sempre principalmente nesses repositórios públicos grandes, como o DockerHub, é importante que você veja se tem aqueles selos né de autor verificado, de imagem oficial. Isso sempre vai ter ali ao lado do repositório da imagem. Isso ajuda você a entender se você de fato está baixando 1 imagem de 1 fonte confiável né? E qual é o desafio? Como detectar isso em meio a, sei lá, 500 alertas de vulnerabilidade que geralmente essas ferramentas acabam voltando pra gente de 1 imagem, sei lá, débil estável, que geralmente é 1 imagem que está ali abaixada num repositório oficial, segura, mas essas ferramentas trazem 1 série de vulnerabilidades que pra tratar às vezes é 1 verdadeiro desafio, literalmente

**[03:33]** como está falando aqui o Bullet Point, né? A IA em ação. O agente vai cruzar o o ID, né, da CVE com bases em inteligência externa e identificar o que não é apenas 1 bug, mas 1 tentativa na verdade de 1 invasão ativa. Então geração de evidências para auditorias né. É muito comum isso ajuda bastante empresas que têm auditoria de ISO né? Iso 27 0 0 1 é muito comum aí empresas grandes terem pra fazer com que os seus clientes se sintam mais seguros né, em onde está colocando seus dados em quem está confiando né. Então é 1 processo lento e manual quando a gente faz isso sem 1 processo de automatização porque são muitos documentos, são muitas coisas pra ver. Então a IA sendo trabalhada ao lado de 1 agente pode ser 1 grande aliado, né? Auditoria contínua.

**[04:27]** A IA ah ela vai atuar então como 1 pré auditor garantindo que as evidências elas vão estar prontas e organizadas antes de você de fato entrar com a certificação de 1 dessas auditorias aí né. E qual que é a vantagem? Reduzir o tempo de preparação para auditorias de semanas pra menos tempo né. Eu não diria que minutos mas eu diria que muito menos tempo do que você passar às vezes semanas ali elaborando relatórios e elaborando situações ali de maneira muito manual. Então o que a gente vai fazer? Vamos fazer 1 triagem do backdoor vamos escanear 1 imagem real que é 1 Python 3.11, né? Reportando 50 CVS.

**[05:15]** Essa imagem reporta então em torno de 50 CVS. O fluxo do meu lábio vai fazer o quê? Vai carregar 1 json do triv, ignorar os falsos positivos e focar 100 por 100 no do x z que é o meu cve 20 24 39 4 gerando 1 plano de ação imediato né? Então aqui eu vou só olhar aqui a minha execução do slide, então eu vou rodar esse cara aqui que é o meu lápis módulo 7 deve ser mas vamos ver como esse cara funciona na prática seus agentes quem é o agente, qual o dele, quais são as ferramentas que ele vai utilizar e qual é o que ele vai trabalhar em cima do. Vamos ver lá então.

---

← [O PODER DA IA COM SEGURANÇA NO SLACK/TEAMS (PT-3)](../m06/d06-m06-a03-o-poder-da-ia-com-seguranca-no-slack-teams-pt-3.md) · [PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-2)](../m07/d06-m07-a02-priorizacao-inteligente-de-vulnerabilidades-pt-2.md) →
