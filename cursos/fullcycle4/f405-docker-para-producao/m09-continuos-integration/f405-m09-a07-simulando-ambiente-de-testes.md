---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 7
titulo: "Simulando ambiente de testes"
duracao: "10:51"
status: transcrita
conteudo_id: 16853
video_id: "de395bcb-aa01-4b44-8c6a-a232861742a7"
temas: []
---

# Simulando ambiente de testes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Montando step Build for CI](../m09-continuos-integration/f405-m09-a06-montando-step-build-for-ci.md) · [Montando step de análise de vulnerabilidades](../m09-continuos-integration/f405-m09-a08-montando-step-de-analise-de-vulnerabilidades.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar um ambiente simulado para testes na esteira de CI. Depois de já termos feito um build para o CI, agora vamos levantar todos os containers necessários para poder realizar os testes. Então, serão duas etapas separadas. O runTest nós vamos apenas colocar um echo. Você vai rodar os testes pertinentes da sua aplicação, enfim, para poder avaliar tudo o que seja necessário. Nosso foco está em como organizar esses containers para poder garantir que de fato eles subiram e estão saudáveis. Eu já tinha mostrado um Docker Compose de CI que está presente aqui na raiz da aplicação do NestJS Project. Vamos ter dois containers para poder simular, um banco de dados e a própria aplicação NestJS. Essa aplicação NestJS, como eu já tinha mencionado, vai tentar pegar a imagem com a tag CI que já foi gerada pelo build for CI.

**[01:13]** Então, como está declarado aqui, ele já vai pegar essa imagem e não vai fazer o build, mas é muito comum que a gente queira testar local, levantar todo esse ambiente e não temos a imagem ainda. Aqui no build, se ele não encontra a imagem, ele acaba usando o build e montando a imagem, usando o Dockerfile de produção e o Target CI. Ótimo. Também nós temos aqui as configurações de deploy com limitação de CPU e memória. Isso aqui é muito importante. Nós devemos sempre entender que ambiente de container é ambiente limitado. Então já use isso em desenvolvimento, use no CI, porque essa limitação já vai apontar possíveis problemas de utilização de recursos de forma demasiada. Também já temos as restrições de segurança com...

**[02:11]** o CapabilityDropAll usando aquele princípio do mínimo privilégio e o SecureOps com o NewPrivilegesTrue. Então aqui nós capamos totalmente o container de qualquer tipo de privilégio. Ele só vai rodar o servidor web lá e não vai fazer mais nada. Também podemos ter um health check para ele. caso o comando que está no CI seja um comando que vai levantar um servidor. Nesse caso, estou rodando contain o menos f barra derba nu apenas para garantir que o container esteja de pé. Porque eu quero deixar a aplicação livre para poder rodar a minha bateria de teste. Se eu rodar aqui um node dist index.js, isso pode atrapalhar os meus testes. Isso aqui serve para o caso dessa aplicação.

**[03:01]** Eu não quero isso. Mas pode ser que você vai rodar o comando para valer da sua aplicação e depois rodar a sua bateria de testes. Então vale a pena colocar um health check fazendo um curl apontando para o endereço Isso aqui faria com que se esse barra health não retornasse alguma coisa válida aqui com 200, por exemplo, ele vai retornar um exit 1, demonstrando um erro ali no GitHub Action, quebrando o CI. Eu fiz também essa configuração de health check para o banco de dados. Coloquei limitação também de memória e de CPU. Então, aqui ele vai rodar o pgIsReady. vendo se ele está OK no intervalo, no máximo de cinco tentativas, e o meu container principal precisa que esse banco esteja funcionando. Então, ele tem um depends on com condition service health, não é um depends on comum. Então, organize muito bem esse ambiente para que você tenha essa confiança que os seus containers estão rodando. Então, com isso aqui, vamos para o ci.yml Nós vamos criar um up containers com a instrução run. Rodando um docker com pose-f, apontando para o caminho do arquivo, fazendo um up. Agora, se eu uso o up dessa forma, ele vai travar o terminal.

**[04:41]** como nós fazemos localmente. Temos que passar a opção "-d", mas a opção "-d", que significa o Detach, ela vai liberar o terminal, mas não temos certeza se os containers estão rodando, se eles estão saudáveis. Então, isso é um problema, porque como eu vou garantir? Ou eu uso uma próxima etapa, para poder fazer um wait ou rodar algum comando para ver se esses contents estão ok, ou tenho que arrumar alguma alternativa aqui. O Docker Compose Up permite trabalhar com duas opções de wait e elas precisam que você coloque o modo detect ativo. Então, eu posso passar apenas o menos menos wait. Ele fica esperando os serviços ficarem running ou healthy ou com o timeout, o waitTimeout passando o número de segundos que vai esperar se passar aquele número de segundos ele vai retornar um erro que seria o caso mais adequado aqui. Então vamos colocar um timeout de 10 segundos, enfim, isso você vai configurar de acordo com o seu projeto. Cada Docker Compose pode demorar um pouco. Logo em seguida, temos os testes. Aqui, vamos rodar apenas um echo de Running Tests. Não importa quais testes estejam sendo executados. Mas se eu estou executando os testes, significa que os containers subiram corretamente.

**[06:27]** Então, vamos... Eu fiz alguma modificação no dockerfile? Deve ter adicionado algum comentário ou algo assim. Deixa eu descartar. O que foi feito? Pronto, pra depois não termos nenhuma surpresa. Vamos publicar. Aqui eu preciso fazer aquele recurso técnico, que não é o gambiarra com "-f", por conta do meu histórico de commits. E vamos avaliar aqui mais uma vez. Agora vai ser muito rápido também, porque temos o cache no build for CI.

**[07:28]** Então ele vai lançar uma série de caches Cache, cache, cache, já tá pronto O que mais demora é exportar o cache de volta Que é o que ele tá fazendo E também fazer o load Ele tá carregando os layers, exportou pro GitHub o Action Cache. Agora vai subir os containers. Tem que baixar o Postgres. Então aqui ele vai mostrando, o container tá sendo criado e tal. Ok. Então aqui já subiu e estamos rodando os nossos testes. Podemos fazer uma prova dos 9 aqui no CI. Se a gente não colocar o password do Postgres, eu acredito que ele vai achear. Que ele vai exigir pelo menos um password. Pronto.

**[08:48]** E o objetivo do CI é justamente isso, ter um CI eficiente que a gente possa rodar no menor tempo possível, 58 segundos apenas. Tudo bem que nós não temos muitas coisas, mas ele está otimizado, utilizando as melhores práticas. Já está no Build for CI, já exportando a imagem. Agora ele vai subir os containers. Vai pegar o Postgres. Vamos ver se ele vai lançar um erro. Pronto. Aqui ele já Não conseguiu subir o pós, agora sim aconteceu a falha. Não precisou nem esperar os dez segundos. A ideia é justamente essa. Então aqui eu vou voltar exatamente como estava. E depois eu faço o commit.

**[10:17]** Não significa que rodar os testes precisa ser apenas uma etapa, pode ser várias. Você pode rodar uma camada de testes mais rápida, depois ir rodando outras mais lentas, porque se as mais rápidas derem erro você já tem um feedback mais rápido. Enfim, aí já seriam boas práticas de integração contínua que nós não vamos focar aqui. A questão justamente é preparar esse ambiente que nós fizemos aqui, permitindo avaliar se a aplicação está OK rodando uma bateria de testes.

---

← [Montando step Build for CI](../m09-continuos-integration/f405-m09-a06-montando-step-build-for-ci.md) · [Montando step de análise de vulnerabilidades](../m09-continuos-integration/f405-m09-a08-montando-step-de-analise-de-vulnerabilidades.md) →
