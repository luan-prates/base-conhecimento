---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 13
titulo: "Policies e health scores"
duracao: "10:59"
status: transcrita
conteudo_id: 16712
video_id: "7a0b0aa9-cd2a-4568-87cb-098723c89650"
temas: []
---

# Policies e health scores

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Boas práticas na correção das vulnerabilidades](../m08-docker-scout/f405-m08-a12-boas-praticas-na-correcao-das-vulnerabilidades.md) · [Introdução a integração contínua](../m09-continuos-integration/f405-m09-a01-introducao-a-integracao-continua.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre as policies e health scores, que são duas informações do Scout que vão complementar a análise de vulnerabilidades. Nós aprendemos lá atrás... que essas vulnerabilidades encontradas é o escaneamento das imagens através de uma série de informações, como detecção do sistema operacional. Aí ele vai saber quais são os pacotes, os componentes a serem analisados, vai pegar também package.json, compose.json, qualquer coisa da sua linguagem de programação vai analisar uma série de metadados e também binários. No final das contas, teremos aquela lista de CVEs. Mas somente a CVE não garante que a nossa imagem seja confiável e segura. Nós queremos garantir também se a imagem tem usuário non-root com o padrão, se ela tem um S-Born, se ela não tem nenhum componente que tem algum tipo de licença que vai comprometer o software, comprometer de forma legal, que aí o software teria que ter o código-fonte aberto, enfim, essas coisas acontecem. Então, a ideia de políticas é termos regras que não necessariamente são voltadas para as CBIs que são analisadas, mas que são complementares para que nós possamos garantir essa confiabilidade e segurança.

**[01:30]** Eu já fiz o tagueamento dessa imagem na SGS para o Argentina Luiz e já subi para o Docker Hub. Então, aqui no meu Docker Hub, isso acaba ficando público também, eu tenho aqui o score dessa imagem. Apesar que ele está mostrando aqui o símbolo com um erro, ela está classificada como C e antes estava como D. Quando clicamos aqui, temos Muitos itens. Cada um desses itens são as políticas, as policies. Então, esse health score é baseado no número total versus o quanto você cumpriu. Essa imagem cumpriu quatro dos pontos, apesar desse no agplv3license estar aqui bugado. Ele foi cumprido porque eu olhei aqui no painel do Scout. Acho que aqui está bem melhor de olhar. Nós não cumprimos apenas esses três aqui. E um deles, inclusive, é por conta do S-Bone, que nós não fizemos a inclusão. As outras duas não têm dados para ser analisado, então ele coloca esse símbolo aqui, que não tem data e não tem never.

**[02:56]** Vamos fazer o comando do bake, "-sbone="true", e subir a imagem novamente. A diferença agora é que vai ter o sbone juntamente ali como um item da imagem, que é muito rápido, ele gerou ali com shift, então tenho que fazer a tag, porque estou gerando sem o namespace correto e agora só fazer o push novamente, isso vai subir a camada, a layer da imagem. Pronto!

**[03:54]** Vamos atualizar aqui, novamente. E aí ele vai analisar, demora um pouco. Depois de subirmos novamente, ele corrigiu os bugs de interface, agora ele está mostrando o rank C, que nem estava sendo mostrado aqui, e agora não dá mais o bug, ele não anulou a gpl license, mas não mudou nada, exatamente porque Aqui ele mostra detalhes que o provenance precisa estar com o modo maxmode. Nós fizemos apenas o padrão, que é o que o docker gera. Então eu vou rodar exatamente esse comando com o provenance maxmode. Vou taguear a nova versão da imagem e fazer o push.

**[04:54]** Ele vai subir aqui um novo layer. Pronto. Vamos atualizar. Novamente, à esperança que ele analise rápido. Agora nós cumprimos essa parte aqui, é só questão de Antes tinha duas violações, que não tinha o sbomb e nem o provenance no modo máximo. Agora tem os dois. Aqui tem mais ou menos de um minuto, ele já muda. Aqui o health, que ele está analisando novamente. E o supply chain attestations. Vamos aguardar.

**[05:53]** E aqui está. Qual é o ranking da imagem? A. Ela não tem o usuário root, que isso aqui eu já tinha comentado, muito importante. E ao acrescentar o sbone com o provenance, ele identificou a imagem base e também o noalldatedbaseimage. E agora temos uma imagem que cumpre todos esses pontos. Aqui, na parte de Policies, temos a listagem de todas elas. Podemos ativar ou não desativar. Tem a parte aqui de adicionar outras Policies também. Temos outras cinco Policies. Mas a Docker está trabalhando em fornecer um ambiente... Eu sou o Docker Captain, participo das reuniões, nós já tivemos uma amostragem do ambiente que eles estão trabalhando para permitir as policies personalizadas. Seria muito importante, porque cada aplicação tem um contexto, você pode criar um código fonte que vai ser executado para poder analisar alguma coisa em toda essa análise que está acontecendo. Então, isso permite essa complementação para as vulnerabilidades. É fantástico.

**[07:21]** termos um ambiente como esse sem um custo grande porque quando eu tô falando de custo em relação a tempo é muito rápido eu só pausei o vídeo mas ele demorou um dois minutos para poder fazer essa análise uma aplicação maior demoraria um pouco mais mas é o preço que a gente tá pagando para ter mais confiabilidade e segurança eu loguei em uma conta de teste que eu tenho que não tem esse plano pró porque eu já tinha dito que Somente, e agora é o momento oficial da aula, inclusive, para poder lembrar que somente o Docker Pro nós temos acesso ao Health Score, que é exatamente essa parte que está aqui. À parte de policies, nós temos acesso, como ele deixa as policies disponíveis, nós podemos ter noção em quantas imagens estão violando as policies e outras estatísticas. Mas a imagem aqui, no momento que eu clicar nela, não teremos aquele ranking. É como se fosse um selo. Ele vai mostrar o que está aplicado ou não, mas não teremos aquele selo.

**[08:44]** Ele está mostrando as vulnerabilidades que eu tinha feito a integração, mas não vai mostrar aqui. Então, o que ele está adicionando nesse plano é justamente, poxa, como se você tivesse uma garantia e não apenas uma verificação de alguns pontos. É uma confiabilidade que a plataforma da Docker está provendo. Através do comando docker scout policy, podemos ter essa listagem, essa verificação local. Inclusive é possível passar o Exit Code com um erro para o terminal. Se eu tivesse colocando isso no CI ia dar um erro, não cumpriu todas as políticas. Que legal isso! Mata todo o processo e eu não faço o meu CI. Para usar esse comando basta passar a imagem com o namespace oficial. Isso é importante, você não vai conseguir passar uma imagem com um nome básico, ou qualquer nome que você esteja criando, porque ele vai puxar essas políticas da sua conta. É só esperar a análise. E, obviamente, aqui ele tem que mostrar que eu cumpri todos os pontos. Aí, BTVS Bone, Providence... Aqui ele mostraria com sucesso que eu estou cumprindo os 7 das 7.

**[10:12]** E aí tem a questão de ignorar quando não fizer sentido alguma Por exemplo, essa da imagem base Se eu estiver criando uma imagem que vai ficar sendo distribuída de forma aberta Não teria sentido deixar essa policy ativa, poderia desabilitá-la Porque é uma imagem que outros iriam construir as suas próprias imagens com essa Eu não poderia exigir essa política, então ela pode ser desabilitada. Como pode ser acrescentada, depois nós teremos as políticas personalizadas, enfim. É um cenário que dá mais confiabilidade ainda para a produção das nossas imagens.

---

← [Boas práticas na correção das vulnerabilidades](../m08-docker-scout/f405-m08-a12-boas-praticas-na-correcao-das-vulnerabilidades.md) · [Introdução a integração contínua](../m09-continuos-integration/f405-m09-a01-introducao-a-integracao-continua.md) →
