---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 14
titulo: "Testando Refatoração Até Desaparecimento no Gráfico"
duracao: "05:50"
status: transcrita
conteudo_id: 18124
video_id: "74a3af65-02a9-407b-a2f6-e590c5f15efe"
temas: []
---

# Testando Refatoração Até Desaparecimento no Gráfico

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Refatorando e Verificando Mudança no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a13-refatorando-e-verificando-mudanca-no-grafico.md) · [Finalizando Refatoração Piloto](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a15-finalizando-refatoracao-piloto.md) →

## Transcrição

**[00:01]** Bom, pessoal, ele fez a nossa refatoração aqui no Stripe Gateway. O Stripe Gateway, ele não era um cara extremamente perigoso. Se eu não me engano, ele estava até na nossa parte azul, mas ele faz parte em relação a essa parte de pagamento, já que a gente estava trabalhando com essa injeção de dependência. Então, a gente consegue ver aqui. As mudanças que aconteceram antes aqui. Eu acho que o mais importante em relação ao Stripe Gateway aqui é que ele está mais próximo agora da nossa linha verde lá. Então esse aí eu acho que é um dos pontos importantes. Então ele saiu de 0,43 para 0,20. Agora, só o Order Service importa o concreto. Então, a estabilidade dele subiu. Então, galera, vamos tentar olhar para o gráfico que fica muito melhor daqui para frente para a gente ver, porque a gente tem que tirar os caras da zona de perigo.

**[00:56]** Então, esse é o nosso exercício, mas eu estou fazendo bem aos poucos aqui, tá? Mas depois, na hora que a gente pegar o jeito e entender, eu vou pedir para ele fazer tudo de uma vez seguindo esses padrões, tá? Então... Vamos lá, olha como é que ele está nesse momento, certo? Então, onde que está o nosso Payment Gateway aqui, o Stripe nosso? Cadê? Aqui, olha. O nosso Stripe está aqui, olha. Eu não dei um atualizar ainda. Então, agora, olha, ele usa o Stripe, aqui, olha, tem o Payment, esse cara aqui que a gente criou naquela hora, o Payment Gateway, né? E agora o Stripe está dependendo dele, o Stripe está dependendo... também dos tipos, né?

**[01:43]** E ele também está dependendo desses caras aqui, dessa zona de dor aqui, né? Que é o cara que a gente quer trabalhar. Mas primeiro, eu comecei aqui com as interfaces, etc. Já que eu estava mexendo com pagamento, eu já fiz esse cara. Agora, o que eu vou fazer? Eu vou atualizar e, em tese, esse meu Stripe tem que ficar mais perto dessa linha agora aqui, por conta que a proporção dele deve estar melhor. Então, eu vou rodar de novo aqui esse camarada. E vou atualizar aqui o nosso gráfico. Vamos ver o que vai acontecer agora aqui. Pera aí. E agora eu atualizei aqui e ele não está aqui perto. E eu já sei por que ele não está aqui perto, galera. Isso é um ponto importante.

**[02:29]** Esse meu sistema, da forma como eu coloquei, ele não vai trazer todas as classes. Ele traz as mais, vamos dizer... As que têm mais prioridade, vamos dizer. Se eu não me engano, eu trago as 12 que têm prioridade. E como o Stripe saiu, no final das contas, como que eu posso dizer, dessa zona de perigo, ele nem está sendo plotado no gráfico. Então, não teve graça esse cara aqui. Mas a gente já percebeu que a gente Consegue trabalhar ajustando essas dependências dessa forma. O que eu vou fazer agora vai ser o seguinte, Tá? Eu quero fazer agora uma refatoração maior, mas trabalhando realmente nessas classes mais complexas para a gente utilizar.

**[03:21]** Tanto de log, quanto na parte de database, quanto nessa parte de utils e etc. Que são os caras aqui mais fortes. Então, o que eu vou fazer agora aqui? Eu vou... Fazer o seguinte, eu vou primeiro dar um commit aqui, né, eu tinha feito uma verificação com eles, com o sistema, né, que ele não tava dando, porque que ele não tinha plotado, né, então se eu quisesse eu tinha que botar 16 itens pra aparecer somente pra o nosso camarada do payment, do Stripe aparecer, daí eu falei, eu não preciso, eu não quero, se o Stripe tá saudável, não tem problema dele não aparecer mais no gráfico, tá?

**[04:08]** Estou fazendo um commit. Mas agora, o que eu vou querer fazer? Eu vou fazer o seguinte. Eu vou fazer, novamente, um handoff. E o que eu quero fazer agora vai ser refatorar o nosso shared.database. Então, eu vou colocar aqui. O que eu quero fazer? Refatorar o shared.database.ts usando o TDD e tirar completamente. Completamente da zona de perigo. Por que que eu tô fazendo um handoff agora aqui? Porque eu vou criar uma nova sessão, eu poderia criar uma nova sessão e começar do zero de novo e etc, eu até conseguiria, tá? Mas, já que eu tô com isso aqui de handoff, eu vou fazer isso sempre pelo menos pra você ter mais uma ideia de algo que possa te ajudar no dia a dia aí com o IA, Tá? Então ele vai fazer esse handoff e vai fazer a...

**[05:10]** Para aquilo funcionar com a gente. Assim que ele terminar esse handoff, o que a gente vai fazer? Aí eu já vou fazer algo um pouco mais ousado depois. Eu vou primeiro resolver o database e depois, uma vez que a gente aprendeu a resolver esse database e funcionar, eu consegui tirar ele ali do gráfico, eu vou pedir para ele fazer isso em batch, para ele resolver todos. Esses caras em perigo e vamos ver se a gente consegue e tudo mais, tá? Então vamos aguardar esse handoff gerado aqui e no próximo vídeo a gente faz essa refatoração do database.ts

---

← [Refatorando e Verificando Mudança no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a13-refatorando-e-verificando-mudanca-no-grafico.md) · [Finalizando Refatoração Piloto](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a15-finalizando-refatoracao-piloto.md) →
