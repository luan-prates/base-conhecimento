---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "CI/CD configuration"
aula: 2
titulo: "Criando um repositório do dockerhub e secrets no github actions"
duracao: "15:28"
status: transcrita
conteudo_id: 12810
video_id: "e82dc313-55ac-4853-b957-4c0a0f005a8f"
temas: []
---

# Criando um repositório do dockerhub e secrets no github actions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [CI/CD configuration](f334-m24-ci-cd-configuration.md)

← [Revisando o workflow de CI/CD](../m24-ci-cd-configuration/f334-m24-a01-revisando-o-workflow-de-ci-cd.md) · [Executando a imagem final da aplicação](../m24-ci-cd-configuration/f334-m24-a03-executando-a-imagem-final-da-aplicacao.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula. Chegou a parte da gente configurar lá no nosso registry, no caso a gente está usando o dockerhub o registry do dockerhub, para fazer funcionar a nossa querida imagem. Então bora lá, o que a gente vai fazer? Eu vou ver aqui qual é o nome que a gente definiu. Então, é isso aqui. FCT, catálogo de vídeos Java. Vou criar esse repositório aqui. E repositório do catálogo de vídeos do CodeFlix. CodeFlix. Show! Então, vou criar ele como público e muito cuidado, né? Se for criar como público, que é o grátis, se não deixou nenhuma credencial no seu repositório, já ensinei para vocês no curso, mostrei, tudo que é credencial é variável de ambiente, até de referência as configurações da aplicação não dá pra ser externalizado signutual factors, mas beleza, então temos aqui o nosso repositório criado, e inclusive vamos ver como é que ficou lá os nossos actions, se ele executou a gente fez um merge aqui no eu fiz um merge recentemente da branching e tem tem um teste quebrando aqui e aqui também tem um um problema com o Kafka, depois a gente

**[01:40]** dá uma olhada nisso aqui pra fazer funcionar beleza ah, é só um teste quebrado mesmo o log do Kafka não fez muita diferença então é esse teste aqui que cloak authentication e aí a gente tá recebendo um timeout aqui depois a gente dá uma olhada nele deixa eu já até deixar ele separado aqui então o timeout aqui depois a gente dá uma olhada nele deixa eu já até deixar ele separado aqui ó show esse carinha aqui a gente tem que dar uma olhadinha nele porque ele tá dando timeout mas beleza então vamos lá a gente já criou nosso repositório agora no no no github actions a gente tem que ir lá na settings do repositório e configurar as environments, então a gente tem que configurar aqui basicamente, vamos lá no nosso CICD, a gente tem que configurar o docker hub user e o docker hub password, então docker hub user, configure environment, allow administration, environment, allow administration, environment secret, ah pera ai, environment, não pera ai que eu criei esse environment, vou deletar esse environment, na verdade eu vou criar um novo environment, e dá pra configurar aqui também, não precisamos do environment, a gente consegue colocar aqui environment secrets, vai ter que voltar aqui mesmo, então beleza, o environment de CICD, configure environment beleza e vamos adicionar secrets, secret name dockerhub user, a dockercker hub não precisava necessariamente ser uma secret

**[03:27]** mas vamos deixar assim, então vou colocar aqui, deploy de sexta e a gente vai precisar do docker hub password, cadê, add secret e aí esse a gente pega aqui nos settings, esse a gente pega aqui nos settings, na verdade tem que pegar do seu usuário, então my account, security e aqui a gente vai pegar o token, então gethub actions token, eu acho, deixa ver se eu salvei esse token em algum lugar, pera aí, boa tinha salvo o meu token aqui, vamos ver se vai funcionar. Então, eu vou colocar aqui e vou dar um add secret. Beleza, então cadastrei aqui o meu token, tanto o meu password quanto o meu user, né?

**[04:20]** Beleza, então vou voltar lá, vamos para o nosso repo. Tá aqui, já tá configurado as nossas credenciais, beleza. O que mais que a gente precisa configurar? Mais nada, né, basicamente é isso. Agora é só fazer o teste lá passar. Eu vou executar ele, eu vou executar na mão. run run work if Vou fazer uma execução na mão para ver se ele vai continuar quebrando e a gente vai dar uma olhadinha ali no teste. Enquanto passa, vamos ver aqui o que esse teste abre de margem para timeout.

**[05:09]** 200... deixa eu ver quanto é que está a configuração de timeout aqui dele. application test... é, o read timeout ele tá bem baixinho né, acho que a gente pode subir um pouquinho como tá rodando num outro... não é na minha máquina né, tá rodando no GitHub Actions, a gente sobe um pouquinho só pra evitar esse tipo de coisa aqui também aqui também se bem que se subir tanto eu vou mexer só no do keycloak que daí eu sei que é mais controlado porque os outros a gente também tem testes deixa eu ver se a gente tem algum teste aqui de timeout não temos então beleza eu vou subir só do keyclock por hora?

**[06:11]** na verdade eu vou fazer o seguinte ó eu vou mexer direto na master nom, beleza vou comentar esse cara é... upgrading timeout upgrade não né? Increasing Timeout E aí a gente... Ah, já deixa eu aproveitar ó, fazer o seguinte, vou mexer no CI e colocar aqui essa branch de sessões e colocar aqui essa branch de sessões. Porque daí quando for dessa branch... Não, como a gente também vai, na verdade, já aproveitar os dois testes, a gente coloca os dois aqui, beleza? E aí aqui no CI, a gente tira os sessões.

**[07:01]** Git push. só em seguinte, push, só pra gente ver funcionando, depois a gente muda. Tá rodando o teste ainda, é, ele falhou mesmo o teste. Beleza, não tem problema. Deixa eu cancelar esse workflow então. Vamos voltar aqui. Agora a gente tem... O push. Já puxei, deixa eu ver se já puxei. Já puxei, inclusive. Beleza. já puxei inclusive beleza vou abrir o pull request Como eu não mergei, ele não vai identificar que o GitHub Actions mudou.

**[08:17]** Então deixa eu mergear. Vamos ver se agora ele trigigo, beleza. Se não é que ele trigo da main, mas como está mergeado, da próxima vez ele vai trigar também da minha branch. Vamos ver se agora passa. Está executando ainda, 2 minutos e 40 já. Está executando ainda, ainda não mostrou nenhum teste quebrado. Talvez esse increase de timeout de fato tenha arrumado, né? Porque como muda de ambiente, às vezes não performa tão bem, né? Tem vários fatores aí que tornam o teste meio fleque quando mexe com timeout, né?

**[09:02]** O ruim de deixar muito alto é que se alguém introduzir algum problema, esse cara vai demorar muito para falhar por conta do timeout mais alto. Mas, isso é coisa que dá para ir ajustando aos poucos. Bom, está executando ainda, vamos aguardar. Bom, teve alguma resposta aqui, vamos ver, será que passou? Ah, passou, todos os testes passaram já. É que logou tanto que demora para fazer o tail de tudo aqui, né? Depois pode ser interessante tirar esse log aqui, né? Para não ficar poluindo tanto, mas já passou a parte de teste, agora tá na parte de build, né, então, gerar o jar da aplicação, configurar os build tags, fazer login e deploy, né, então, nosso objetivo é que essa parte, especificamente, passe com sucesso, pra garantir que a gente está com a nossa imagem bonitona aqui.

**[10:07]** Então, está fazendo o build, o build é bem mais rápido, então já buildando o infrastructure que demora um pouquinho mais mas agora já tá construindo o jar, então já passou, vamos ver aqui o login e se as credenciais que eu havia colocado lá no docker hub ainda estão válidas, né? username and password required falhou ali então vamos corrigir esse cara bom, vamos ajustar porque eu acho que eu já entendi, eu fiz uma configuração errada aqui, na verdade eu configurei environment secrets quando tinha que configurar repository secrets então vamos fazer esse ajuste deixa eu vir aqui no environment eu criei esse environment, mas na verdade a gente vai utilizar o repository secrets aqui então é deploy de cesta os vitórios secretos sexta deixa só garantir que é isso mesmo ele se depor de sexta adicionar a sua super segredo e vou configurar este novo segredo que é o péssaro que eu vou pegar aqui e boa agora sim e esse env na verdade a gente pode deletar

**[11:48]** a gente não vai usar esse environment a gente vai deixar ali no repository secrets vamos agora rerun faded jobs rerun vamos ver se agora ele vai pegar a variável correta beleza ta buildando já o jar, agora é a hora da verdade opa, incorrect username or password, então eu acho que eu peguei um password já talvez antigo ou inválido deixa eu ajustar ele, vou gerar um novo e vou atualizar aqui, actions pwd aqui então vou myaccount security git hub actions token que diz Read, Write, Delete, na verdade ele é Read and Write.

**[13:07]** Deixa eu gerar. Beleza, então gerei o meu novo, já atualizei aqui o meu password, deixa eu só atualizar aqui o meu... Como é que chama? Username, certinho, beleza. Beleza, então estou com tudo já atualizado e já até tá salvo agora vamos lá de novo no nosso cara que está faltando e o rio feira de jobs agora estou com a senha certa e coloquei o usuário certo. Vamos ver se agora vai. Deixa eu até abrir aqui o docker hub de novo. Catálogo de vídeos. Beleza, buildando, vamos lá beleza Opa, agora foi, agora foi, hein?

**[14:33]** Agora foi. Logou com sucesso. Tinha colocado o token inválido mesmo. Então, ó, já tá puxando, puxou. Se a gente ver aqui pelas tags a gente já vê a nossa main29 aqui com sucesso. Então é isso em, GitHub Actions já configurado e depois que eu percebi que eu não tinha comitado esse cara, então deixa eu até voltar ele e aqui vai ficar assim mesmo e esse aqui a gente pode por aqui ó, sessões que daí toda aula nova por exemplo é... ele builda aí os testes e não precisaria ficar fazendo deploy pros pros hashtags né, então é...

**[15:19]** CI, porta, sessões, branches poxa, show de bola então galera

---

← [Revisando o workflow de CI/CD](../m24-ci-cd-configuration/f334-m24-a01-revisando-o-workflow-de-ci-cd.md) · [Executando a imagem final da aplicação](../m24-ci-cd-configuration/f334-m24-a03-executando-a-imagem-final-da-aplicacao.md) →
