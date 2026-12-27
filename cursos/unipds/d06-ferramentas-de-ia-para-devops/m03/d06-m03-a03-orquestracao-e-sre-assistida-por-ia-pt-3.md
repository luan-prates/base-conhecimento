---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para DevOps"
modulo: "Módulo 03"
aula: 3
titulo: "ORQUESTRAÇÃO E SRE ASSISTIDA POR IA (PT-3)"
formato: video
duracao: "05:59"
status: transcrita
video_id: "6a26f8860d5be81b5d31203e"
temas: []
---

# ORQUESTRAÇÃO E SRE ASSISTIDA POR IA (PT-3)

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para DevOps](../d06-ferramentas-de-ia-para-devops.md) › [Módulo 03](d06-m03.md)

← [ORQUESTRAÇÃO E SRE ASSISTIDA POR IA (PT-2)](../m03/d06-m03-a02-orquestracao-e-sre-assistida-por-ia-pt-2.md) · [REDUZINDO MTTR COM INTELIGÊNCIA AGÊNTICA (PT-1)](../m04/d06-m04-a01-reduzindo-mttr-com-inteligencia-agentica-pt-1.md) →

## Transcrição

**[00:08]** Então quem já fazia aqui agora? Beleza, vamos fazer a prova dos 9, né? Eu vou olhar aqui, vou dar 1 3, 3 lápis vou rodar de novo esse módulo 3 aqui que que ele vai fazer invés de ser só Nexo API eu coloquei o nome da faculdade então é para ele gerar novas coisinhas aqui para mim vamos ver esse cara daqui do 0 Ele gerou para mim, gerou com nome diferente, né? Ele então ele, AAA variável foi aplicada com informações do meu próprio prompt, né? Lembra que a gente tinha variável app name, né, que está até aqui no meu no meu ops aqui, réplicas, essas informações, elas são pegas do meu aqui, né? 2 réplicas, porta 80, aí a consegue fazer essa assimilação entre a variável que está pedindo 1 informação lá e o meu que fala que informação é essa. Então isso é super interessante. Então, o que que a gente está vendo aqui tem o Nexo API e o NPDS está puxando a mesma imagem de Nexo Porto 80 blá blá ai que que ele vai fazer ele criou Nexo API e o NPDS eu soltei aí o NPDS tá gente coisa que eu fiz ai que ele vai fazer ele deu 1 create de olha aí o nosso próprio a gente foi lá e criou essa informação lá e aí depois ele passou a analisar para ver se vale 1 rolout ou não Então, eu vou fazer o seguinte agora, eu vou lá no meu cubernet de novo, tá vendo que agora tem 1 MPDS e tá em pé. E se eu olhar aqui no deploy, eu também tenho 1 informação aqui nova. Eu tenho Nexo UPDS. Agora eu vou tentar jogar 1 erro aqui, só só de

**[01:48]** sacanagem, eu vou pegar e vou jogar assim. Utilizo obrigatoriamente imagem pública? Não, eu vou colocar assim. Vamos vamos ver se vai funcionar, quem sabe fazer ao vivo. Coloque 1 imagem privada ou genérica que não funciona para forçar o erro no nosso Cannery Analyser. Vamos ver se isso aqui vai funcionar? Aí eu vou fazer o seguinte. Aí o aí o nome pode ser até o mesmo, eu vou executar esse cara aqui. Aí vamos ver o que que vai acontecer agora. Ele provavelmente vai dar 1 no meu API e no PDS. Deixa eu olhar aqui. Deixa eu ver. Ah é porque ele acabou pegando a informação, deixa eu ver, ele, Cannery Analiser, deixa eu ver que deixa eu ver que manifesto que ele criou pra mim agora. Ah ele não mudou o meu manifesto então vamos fazer o seguinte vamos. Sempre dá errado e quando é para dar dar errado de verdade aí não dá errado é isso é muito bom né aí vamos tentar forçar alguma outra coisa aqui deixa eu ver não sei o quê vou tentar dar 1 apagada nas coisas aqui Aí eu vou fazer o seguinte. Aqui beleza, vamos tentar rodar de novo. Se não der errado, paciência, porque até porque a gente está forçando erro pra gente estar fazendo isso mais de hobby, né? Então vamos lá. Olha, o ainda foi aprovado. Vamos ver que arquivo que criou pra mim aqui?

**[03:27]** Ele criou, 1 Nexo, ele continua criando 1, vamos vamos mudar esse cara aqui? Vamos testar 1 última, aí fica o desafio pra vocês, fazer 1 jeito de que o Cannery Analyser dê 1 gritada aí com vocês, tá? Então desenho manifesto com réplica 2 portas, imagem com erro e forçar, erro em. Vamos ver aí deixa eu ver 1 Nexus erro, erro erro. Vamos ver aqui. Aí vamos testar. Não mudou ainda mas então, fica o desafio pra vocês né porque o problema é ele continua subindo certinho aqui com o engenex né viciado em acertar mas então ótimo né porque acho que justamente é esse tipo de problema que a gente não quer ter né mas então fica o desafio para vocês quem quiser forçar o kennery para dar 1 erro né essa imagem para dar 1 erro mas a gente viu que o negócio é tão bom que o negócio não quer errar de jeito nenhum beleza inclusive até o erro funcionou isso aqui é mágico aqui é o sonho de votos então gente pra encerrar essa aula só reforçar pra vocês então a gente criou 2 agentes 1 de SRE para verificar disponibilidade o outro é o nosso arquiteto que já existia pra criar a nossa infraestrutura em Kuberneth beleza E aí a gente criou 1 manifesto certinho, com o modelo apropriado ali, com 1 imagem que a gente queria, com 1 porta que a gente queria, quantidade de réplica que a gente queria,

**[05:08]** e na próxima aula quem já vai ver. Eu acho que é o melhor momento pra gente falar sobre erros, né? A gente vai falar sobre trouble shooting, então, vamos subir 1 imagem zoada e depois vamos corrigir ela aqui, né? Consultar métricas, enfim, a gente na verdade vai subir, né, informações aqui, pra forçar erros, né, de é informações aqui para forçar erros né diagnosticar E aí quem vai ajudar a gente nisso são simulações de prometheus e eagger que são ferramentas super interessantes aí de observabilidade e muito importante para nosso para o nosso cenário aí de de pra você que é profissional ou 1 pessoa que é entusiasta, com certeza já ouviu falar sobre essa parte de observabilidade com o Yegger e Promitels, beleza? Então é isso, até a próxima aula. Valeu.

---

← [ORQUESTRAÇÃO E SRE ASSISTIDA POR IA (PT-2)](../m03/d06-m03-a02-orquestracao-e-sre-assistida-por-ia-pt-2.md) · [REDUZINDO MTTR COM INTELIGÊNCIA AGÊNTICA (PT-1)](../m04/d06-m04-a01-reduzindo-mttr-com-inteligencia-agentica-pt-1.md) →
