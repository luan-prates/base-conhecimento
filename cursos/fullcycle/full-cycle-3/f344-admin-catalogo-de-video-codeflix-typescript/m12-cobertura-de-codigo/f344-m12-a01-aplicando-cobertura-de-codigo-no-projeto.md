---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cobertura de código"
aula: 1
titulo: "Aplicando cobertura de código no projeto"
duracao: "15:38"
status: transcrita
conteudo_id: 11798
video_id: "c9b3169c-9a34-4d70-8d8f-fc14b8cb3f83"
temas: []
---

# Aplicando cobertura de código no projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cobertura de código](f344-m12-cobertura-de-codigo.md)

← [Teste end to end de atualização de categorias](../m11-api-rest-de-categoria/f344-m11-a28-teste-end-to-end-de-atualizacao-de-categorias.md) · [Criando instância do Umzug](../m13-sistema-de-migracao-com-sequelize/f344-m13-a01-criando-instancia-do-umzug.md) →

## Transcrição

**[00:00]** Salve, data, beleza? Continuamos a nossa saga aqui no nosso CodeFlix, nossa admin do catálogo. Terminamos a API de categoria, tudo certo. A gente vai avançar para outros assuntos aqui no curso, mas eu queria parar justamente para poder já deixar um ponto configurado, que é o de cobertura de código. E quando a gente chegar lá mais para o final do curso, que montarmos a integração contínua, o CI, aí nós vamos fazer algumas coisas interessantes sobre isso, mas um assunto que é muito relevante para testes é esse de cobertura de código, porque, normalmente, os testes runners que a gente tem nas linguagens de programação, eles conseguem passar um pente fino nas funções, nas classes, nas linhas de código, e saber se os testes que estão sendo feitos estão contemplando quais linhas de código estão sendo contempladas, quais não estão, e até mesmo ele consegue contar, olha, os testes que estão sendo executados aqui passaram 500 vezes em uma linha de código.

**[01:08]** Essas métricas, esses dados, eles são relevantes. Então, normalmente, as empresas têm uma métrica para poder ter uma certa qualidade ali no software, que a gente tem que ter uma determinada porcentagem de cobertura de código. Ah, vou ter x% dos testes que passaram nas linhas de código, 80% do meu projeto. Então, se no processo de CI não tiver esses 80%, ou tiver 70%, ou 60%, ou 50%, enfim, a gente nem deixa subir a próxima versão para a produção. Então, cobertura de código é algo muito útil, mas, porém, ele é uma faca de dois gumes. Porque não significa que você tenha uma alta cobertura de código, que, de fato, a sua aplicação está funcionando, porque isso depende muito dos seus testes.

**[02:02]** Você pode ter criado testes que não variam input e output de dados. Aí, os seus testes ali estão bem simples, mas estão percorrendo basicamente todas as linhas. Você tem uma cobertura de testes alta, mas não uma cobertura em relação às variações de entrada e saída dos seus testes. Então, cuidado com isso. Não necessariamente você tem que ter uma cobertura muito alta para ter essa qualidade. Então, vamos dar uma olhada como isso funciona aqui no Jest. Nós já temos a configuração aqui, eu acredito que já está devidamente pronta. Vamos dar uma olhada no que a gente tem aqui. Nós temos aonde ele vai coletar a cobertura.

**[02:55]** Ele pode coletar de tanto arquivos .js quanto .ts. Se estivesse com React da vida, teria um .tsx, um .jsx. Então, isso aqui está ok. E qual é o diretório que ele vai mostrar para a gente o relatório de cobertura? Aqui nós vamos ter um relatório em HTML, se a gente quiser. Esse relatório pode servir como referência e tudo mais. E, inclusive, deixa eu até ver se ele não está ignorado aqui, porque esse relatório está ignorado já, porque quando o Nest cria o projeto, ele já coloca ali. Maravilha. E qual é o provedor aqui do próprio coverage, que é o V8?

**[03:44]** Maravilha. Então, vamos pegar aqui a nossa aplicação e rodar um npm run test 2.cov, que vai, justamente, rodar um Jest menos-menos-coverage. Então, já temos um atalho para poder rodar com essa cobertura. Então, não interessa se os testes não vão passar. Ele vai acabar mostrando um relatório. Deixa eu rodar de novo. Como o meu terminal estava menor, ele vai ficar um pouquinho melhor agora para a gente poder analisar. Então, ele vai mostrar aqui qual é a nossa cobertura atual, que está dentro do que eu esperava de 80%, mas ele faz análises para vários tipos de coisas.

**[04:35]** Nós temos os statements, branches, functions e lines. Temos aqui alguns arquivos como interfaces, a coisa que a gente pode ignorar. Então, já vamos fazer isso aqui antes de a gente avaliar tudo. Avaliar outras coisas. Vamos pegar aqui o Jest config. Vou colocar aqui embaixo o coverage pathignorepatterns. Por precaução, a gente vai ignorar nodemods.

**[05:22]** Então, a gente coloca a barra nodemods, a gente está trabalhando aqui com a expressão regular. Eu quero ignorar também qualquer coisa que tenha um .interface.ts. Tenho que tomar cuidado também em relação à pasta share do core, que a gente tem aqui o testing. Esses helpers a gente não quer que sejam considerados, eles podem atrapalhar a nossa porcentagem. Então, vou colocar share testing. Inclusive, isso aqui vai fazer com que até ignorem o nosso módulo share. Se bem que não, porque aqui no share, ele chama sharemod.

**[06:12]** Então, a gente pode colocar aqui também um sharedmod testing. Nós temos um arquivo de validatorrules, que é o que eu tinha mostrado lá no começo do curso. Esse arquivo também não tem necessidade. A gente nem testou com ele, então vamos colocar ele aqui. E qualquer arquivo que seja um fixtures.ts. A gente poderia até colocar... Assim eu acho que vai funcionar. A gente vai ter as fixtures para os outros também.

**[07:00]** Então, agora nós vamos rodar novamente o nosso coverage e vai dar uma diferença. Porque eu acho que o principal lugar que afetou aqui foram as fixtures, jogou a nossa porcentagem para baixo. Vamos ver. Isso está até mais rápido também. Vamos olhar aqui em cima, já aumentou. Aumentou para 90, 87. Deixa eu até pegar aqui para vocês, eu tenho isso anotado, só porque é importante a gente saber a diferença. Os statements... Vou dar um exemplo em relação... Às vezes eu tenho dois console.logs... Numa linha só.

**[07:50]** Então, ele considera isso aqui dois statements, mas uma linha. Então, por isso que tem a separação do line e dos statements. Às vezes pode ser que ele não está conseguindo até identificar uma execução ali e você acaba acertando o seu código para poder aumentar essa porcentagem. Já no caso de branches, tem a ver com os condicionais que nós temos na aplicação e as funções têm a ver com as funções. Então, tem até alguns lugares, os inputs, de forma geral, também a gente poderia fazer aqui um ignore neles.

**[08:38]** Qualquer coisa que tenha um input.ts a princípio. O que mais? Qualquer coisa que tenha também um .d.ts, igual tem lá o arquivo do Jest. Agora, vamos rodar de novo, porque a nossa cobertura está alta. A gente testou praticamente o sistema inteiro, exceto o módulos, né? Só tem uma interface ainda. Coloquei aqui .interface. Na verdade, eu poderia chamar isso aqui de... Parece bem que o .interface não está ignorando, não? Vamos ver aqui.

**[09:29]** Tem um main test que eu posso poder ignorar também ou aplicar um teste nele. Mas não teria necessidade. Ele só está, no momento, iniciando ali o HTTP. Os arquivos de mod nós não testamos, então, olha só, a cobertura nossa está bem alta. E aí, o que eu posso fazer? A cobertura nossa está bem alta. E aí, eu posso chegar aqui na minha aplicação também e colocar um threshold aqui, um coverage threshold, colocando os statements. Se eu pegar essa configuração que eu uso aqui para as minhas aplicações, eu poderia colocar todos aqueles pontos lá em 80%.

**[10:20]** Agora, por que ele está... Ah, porque é global. Eu poderia colocar por arquivo global. Então, agora, quando eu executar com coverage, posso até rodar lá o meu processo de CI com ele. Se caso a minha cobertura estiver abaixo de 80% para qualquer um deles, ele vai crachar os testes, mesmo que todos os testes passem, né? Esse é o ponto. A gente não está preocupado em relação aos end-to-ends aqui, porque o end-to-ends tem uma outra configuração. O Jest está apontando para essa pasta, então, ele não vai fazer o coverage, porque tem que ser nos testes de unidade e o teste de integração.

**[11:11]** Eles que cobrem a nossa aplicação. Ele acabou gerando aqui também o HTML, vamos dar uma abertura nele. Inclusive, deixa eu pegar aqui fora do meu projeto. Está aqui o nosso relatório. Então, ele vai ter aqueles mesmos dados, e aqui eu posso filtrar os arquivos. E aí, quando ele tem uma cobertura um pouco menor em relação também ao threshold que a gente colocou lá, olha que interessante esse dado aqui, né? A gente consegue ver os totais aqui mais facilmente. A nossa cobertura está muito alta. Em relação ao número de linhas, somente 200 linhas não foram inclusas, e a gente tem alguns arquivos aqui que não foram ignorados.

**[12:07]** Mas eu consigo pegar... Vamos pegar a nossa entidade de categoria, que ela está de 100%. Então, a gente consegue ver o quanto ele passou em cada uma das linhas. A gente vê aqui em cima como essas linhas não vão ser repetidamente executadas, porque quando o Node importa o módulo, ele só é executado uma vez. Então, passou uma só. Mas quando a gente começou a chamar a categoria, aí ele vai contando várias vezes. Então, nós passamos 234 vezes nessas linhas aqui. O faker foi usado 42 vezes. E a validação também foi usada bastante, porque sempre que a gente está executando ali atualização, criação, tem algum outro lugar, os testes também executaram, tem os as-features, né?

**[13:07]** Então, ele passou 200 vezes, que é bastante coisa. Em relação aos casos de uso, está tudo 100%, né? O que a gente poderia pegar aqui que não está devidamente coberto? A parte de testing. A parte de fixture aqui, que é 66%. Eu tinha errado aqui no ignore, por isso que eu vi que estava estranho, porque era só passar a expressão regular aqui. Não precisa nem de... Ficar especificando muita coisa, ele abstrai. Você passa ali só o trecho, não precisa de asterisco. Eu tinha colocado interfaces e fixtures aqui no plural, né? Então, toma cuidado para ver se o nome está certinho. Olha agora a cobertura que a gente tem. 94%, atualizando aqui agora.

**[14:02]** Então, teve a validação aqui, a conotification, que aqui vem a questão do branch, né? Ele não conseguiu cobrir ali o else. Essa parte do toJSON aqui também não. E é interessante que um dos pontos da cobertura, quer dizer, você acha que o seu teste está cobrindo o código e não cobriu. Aqui também, o da busca poderia ignorar os DTOs. O porquê que ele não está usando também. Mas, no final das contas, agora, voltando para o... O que eu estou pegando tudo, né?

**[14:54]** Ele até diminuiu o número de linhas porque o ignore tirou, mas a gente só está cobrindo 100 linhas. Então, está muito alto isso aqui. Aí que é a questão. Isso aqui é garantia que o software tem qualidade? Não necessariamente. Nós podemos ter testado pouco aqui a nossa aplicação, poderia acrescentar mais variações de testes. E essa variação de testes, ela não vai mudar a cobertura de código necessariamente. Ela vai até fazer com que as mesmas linhas ali sejam passadas várias vezes. Mas a cobertura em si não. Então, tome cuidado com isso, mas isso aqui é muito importante. E já está aqui também o nosso projeto. Maravilha, pessoal. Então, é isso aí. E até a próxima.

---

← [Teste end to end de atualização de categorias](../m11-api-rest-de-categoria/f344-m11-a28-teste-end-to-end-de-atualizacao-de-categorias.md) · [Criando instância do Umzug](../m13-sistema-de-migracao-com-sequelize/f344-m13-a01-criando-instancia-do-umzug.md) →
