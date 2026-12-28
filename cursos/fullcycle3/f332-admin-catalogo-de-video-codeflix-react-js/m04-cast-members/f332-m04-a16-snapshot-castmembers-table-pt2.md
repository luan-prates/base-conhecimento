---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 16
titulo: "Snapshot castMembers table pt2"
duracao: "09:10"
status: transcrita
conteudo_id: 9492
video_id: "8a71adc1-f75f-46b4-8f0a-321324d367d7"
temas: []
---

# Snapshot castMembers table pt2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Snapshot castMembers table pt1](../m04-cast-members/f332-m04-a15-snapshot-castmembers-table-pt1.md) · [Snapshot category form](../m04-cast-members/f332-m04-a17-snapshot-category-form.md) →

## Transcrição

**[00:00]** Fala, galera, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma aula, galera. Muito feliz de estar aqui com vocês, novamente, pra trazer esse conteúdo maravilhoso aqui do nosso CodeFlix pra que a gente continue interando, tá certo? Continue fazendo aqui as nossas aulas. Agora a gente tá falando de teste, que foi algo pedido pra vocês e eu fico muito feliz de trazer esse conhecimento pra cá. Como você já sabe, nas aulas anteriores, a gente deu início ali na nossa pirâmide de testes. A partir dos testes unitários, a gente vai fazer testes de integração, a gente vai fazer... Inclusive, a gente vai chegar ali pertinho do end-to-end, mas não vai ser necessário. E o que a gente fez na aula passada, vamos dar uma revisada aqui pra que a gente possa fixar os nossos conhecimentos e entender como é que o teste de snapshot, que é o teste ali da base, a gente tá testando o componente meio que de forma unitária, como é que ele vai nos ajudar, tá bom?

**[00:55]** Então, deixa eu aqui abrir meu editor pra que a gente possa voltar ali pra onde a gente parou na aula passada só pra gente dar uma revisada e escrever mais testes, beleza? Então, vem aqui comigo. Deixa eu mudar aqui minha tela. Olha só, galera, a gente parou aqui na aula passada, né? A gente já pegou o nosso components, o nosso Cast Member Table e a gente tem uma melhorada bastante nele. Olha só, vou retornar aqui, pra você que não viu na aula passada, se a gente passou muito rápido, basicamente o que a gente fez, né? Eu criei esse componente aqui no teste e eu já passei alguns dados, já passei meio que um mock pra ele e a gente vai organizar esse aqui um pouco mais na frente. E, olha só, a gente poderia, inclusive, essa parte de data e de meta e tudo mais, a gente poderia passar isso aqui num outro momento, né?

**[01:50]** Então, vou fazer o seguinte. A gente pode vir aqui depois e apagar isso e limpar ainda mais esse componente. Por enquanto ele tá seguindo aqui, já tá suprindo todas as necessidades, né? Aqui, dentro do nosso teste que ele renderiza com empty data, né? Eu simplesmente coloquei o tipo N, porque se eu colocar simplesmente nada, o meu componente vai reclamar. Então, por isso eu posso tipar ele de forma N aqui, pra ter certeza que eu tô forçando a passar um estado aqui onde ele não vai ter dado nenhum, tá? Onde ele não vai ter absolutamente nada, pra saber se ele vai renderizar de forma correta. O que a gente pode fazer aqui agora, olha, tem mais um branch aqui fácil da gente testar, que é esse branch do ator ou diretor.

**[02:35]** Por quê? Porque aqui a gente vai mudar só o tipo da nossa entidade e a gente consegue sim melhorar o nosso teste. Então, vamos fazer isso. O próximo é it, né? Aqui ele vai ser it should. Inclusive, deixa eu colocar o should aqui também, né? No resto dos testes aqui, porque ficou faltando, né? Então, eu vou vir aqui, olha só, it should render. Agora sim. E aqui também, no nosso teste. Correto.

**[03:21]** Então, assim, o nosso teste, entendendo o que a gente vai estar testando aqui agora, é simplesmente esse branching aqui, né? De que se a gente passar o valor 1 no nosso tipo, a gente vai ter um diretor. Caso a gente passe um valor qualquer, a gente vai ter um ator. E aí, pra isso, o que a gente pode fazer é, aqui dentro do nosso componente, a gente vai ter aqui o nosso const. E, opa, isso. A gente vai ter um const aqui e a gente vai ter um as fragment. E a gente vai renderizar o nosso componente normalmente. Então, aqui render. E passando aqui o nosso browser route pra ele. Só pra gente ter um wrapper bonitinho. E aí, o que eu vou fazer agora? Eu vou sobrescrever a prop e a sobrescrita aqui vai ser dentro de data.

**[04:11]** Por quê? Porque eu quero agora forçar que esse componente, ele vai ter o meu data aqui, um type diferente. Então, aqui dentro de data, o que eu posso fazer? Eu posso simplesmente passar um type diferente pra esse componente e com isso eu garanto que quando eu for querer renderizar um ator ou um diretor, eu vou cobrir os dois casos. Então, é muito importante que no nosso test, no nosso snapshot, a gente não cobra só o caso feliz, só o caminho feliz, mas, de fato, todos os caminhos. Então, aqui eu coloquei, por exemplo, deixa eu até voltar aqui.

**[04:57]** Eu vou colocar que a gente vai sobrescrever o nosso data e a gente vai passar um outro tipo pra ele. Então, olha só. Aqui eu vou passar... Isso. Eu vou ter o nosso data. Isso. E aqui dentro a gente vai ter todos os elementos. Então, aqui eu estou já aproveitando os valores iniciais que a gente colocou, estou só sobrescrevendo o tipo. E aqui embaixo agora a gente pode trazer a nossa acessão. Então, eu posso vir aqui e dar um expatch agora pro fragment. Vamos olhar o que vai acontecer. Boa. Então, isso fez com que alguns snapshots ficassem obsoletos.

**[05:42]** Vamos corrigir isso. Vamos atualizar aqui os nossos snapshots e ver se está tudo tranquilo. Olha só. Nosso elemento aqui com o empty data está tudo certinho. Vou salvar nosso código mais uma vez só pra ter certeza. Vamos vir aqui no nosso cover de teste e ver como é que está agora. Agora sim, nosso branching está muito bom. Basicamente, a gente já cobriu quase todos os red flags. A única coisa que a gente pode estar cobrindo logo em sequência, a gente vai ver isso um pouco mais na frente. Não se preocupe. É a parte das ações. Então, a gente tem um botão aqui e a gente pode simplesmente depois verificar que ao clicar nesse botão, esse onclick que ele está sendo chamado, a gente não vai cobrir agora porque eu quero focar muito em snapshots pra que vocês possam ver a beleza do teste de snapshots e como ele ajuda a gente a deixar a nossa aplicação mais testável.

**[06:38]** Vou atualizar aqui os meus snapshots, inclusive. E olha só. Esses snapshots ficam salvos no nosso código. Então, aqui você pode abrir os seus features, por exemplo. No nosso caso, a gente está testando as categorias. E aqui, o nosso cache. Desde componentes, eu agora tenho uma parte de snapshot com basicamente uma renderização, uma representação do render do meu componente. Seria como o browser enxergaria ele. E aí, de novo, toda vez que eu mudar esses elementos, agora eu tenho uma versão diferente desse snapshot. Então, a gente tem vários aqui, cobrindo cada caso. E aí, isso nos ajuda bastante. Belezinha? Então, olha só. Nossa cobertura aqui já ficou bem da hora, bem legal. Vamos ver se tem alguma coisa aqui muito simples que a gente possa tacar.

**[07:25]** Não, acho que é só o one click mesmo, que a gente pode estar trabalhando daqui a pouco, inclusive. Não tem muita pressa em relação a isso. Vamos dar continuidade aqui. A gente pode depois ver essa questão do data aqui também, certo? Mas é corriqueira. A nossa cobertura de teste já está bem melhor. A nossa cobertura total já subiu aqui em 1%. Agora tem 92.3% dos nossos componentes aqui já estão sendo testados. E o que a gente pode fazer é replicar esse mesmo comportamento de novo, de novo e de novo, para os outros componentes que nós temos. Então, olha só. Dito isso, a gente adicionou mais um snapshot. Vamos olhar aqui quais serão os nossos próximos passos. Vou fechar esses elementos aqui para ficar mais fácil para a gente.

**[08:11]** Basicamente, o que a gente vai fazer agora, a gente vai atacar a nossa parte de categoria também. Voltando aqui, a gente sabe que as partes de componente do meu castMembers está bem testado. A gente pode dar uma melhorada nos branches daqui a pouquinho. A gente tem 75% de teste, mas já está bom. Basicamente, a gente tem dois elementos que a gente vai testar aqui, dois elementos que a gente vai testar aqui. Tranquilo. Vamos agora nos preparar para ir para a próxima fase e começar a testar a parte de categorias. Então, galera, eu vou ficando por aqui, para que a gente não adicione tanto conteúdo assim num aula só para você não ficar perdido.

**[08:56]** Eu espero que você tenha gostado dessa aula. Se ficou alguma dúvida, me manda. Me adicione em todas as redes sociais. Você vai me achar como VitorMLK. Eu vou ficando por aqui e eu vejo você numa próxima. Até lá, pessoal.

---

← [Snapshot castMembers table pt1](../m04-cast-members/f332-m04-a15-snapshot-castmembers-table-pt1.md) · [Snapshot category form](../m04-cast-members/f332-m04-a17-snapshot-category-form.md) →
