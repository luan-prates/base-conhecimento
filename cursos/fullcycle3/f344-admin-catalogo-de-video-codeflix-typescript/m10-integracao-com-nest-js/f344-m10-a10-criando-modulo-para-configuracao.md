---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 10
titulo: "Criando módulo para configuração"
duracao: "14:44"
status: transcrita
conteudo_id: 11621
video_id: "8063fd74-4950-43ad-a361-8d62b70e4c94"
temas: []
---

# Criando módulo para configuração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Criando módulo para banco de dados](../m10-integracao-com-nest-js/f344-m10-a09-criando-modulo-para-banco-de-dados.md) · [Validando valores das configurações](../m10-integracao-com-nest-js/f344-m10-a11-validando-valores-das-configuracoes.md) →

## Transcrição

**[00:00]** Continuamos essa saga que nós, CodeFlakes, nós tivemos no catálogo. Na última aula, nós criamos um módulo separado para o banco de dados. A gente viu a importância de ter um módulo separado para poder organizar um código e reusar na aplicação, apesar que na aplicação ali vai ser um módulo que é lá no AppMod apenas, mas às vezes está criando um módulo que vai ser reusado e outros módulos, então ele ajuda muito no reuso. E agora nós vamos trabalhar com configuração da nossa aplicação de uma forma geral. A gente vai ter aqui momentos que a gente vai querer rodar a nossa aplicação com o SQLite, outros momentos com o MySQL. Outras questões também que tiver ali na aplicação, a gente vai querer fazer determinadas configurações em testes, determinadas configurações em desenvolvimento, determinadas configurações em produção, determinadas configurações em outros ambientes.

**[00:54]** Então, é muito importante que a nossa aplicação consiga rodar facilmente em ambientes diferentes, sem que a gente tenha que ficar mudando qualquer coisa dentro do próprio código. Tem que ter algo configurável ali, que eu passo algumas variáveis, enfim, e a nossa aplicação muda a forma dela trabalhar. Então, isso vai dentro do 12-factor que foi criado lá pelo pessoal do Heroku, que são 12 fatores, 12 recomendações para você poder construir uma aplicação que vai se comportar como serviço, que vai rodar muito bem em cloud. A ideia é justamente essa. Esse texto aqui é o texto que já está traduzido, mas tem também a parte em inglês.

**[01:41]** Então, nós temos todos esses 12 fatores aqui. A gente vai trabalhar justamente com configurações. Então, a gente tem que ter aqui... Tem uma parte que ele fala que a gente tem que rodar em qualquer tipo de ambiente. Isso não significa necessariamente que configurar variáveis de ambiente... A gente está tendo uma boa etapa 3 aqui do 12-factor. Não necessariamente. Variável de ambiente vai ser muito bom para rodar a aplicação ali para valer em produção ou para poder rodar em outro ambiente. Mas e quando estiver em testes? Se eu quiser não trabalhar com variáveis de ambiente, se eu quiser trabalhar com valores fixos, se a minha aplicação depende de variável de ambiente, ela está presa.

**[02:31]** Então, o que a gente tem que fazer ali no Nest é criar um ambiente que eu use variáveis de ambiente, mas também outros tipos de configuração. E aí que vai entrar o módulo que o próprio Nest provê, que é o módulo de configuração dele. Então, a gente vai fazer aqui um install do arroba nestjs barra config. Então, ele já provê essa situação para a gente. Se eu chegar aqui antes do config e fazer... Ou melhor, antes do database módulo e fazer um config módulo for root, a gente agora já sabe a diferença do for root e for feature. Aqui ele vai ler um arquivo .env, que vai estar na raiz.

**[03:17]** Já pegando essas configurações, mas ele entrega um serviço de configuração que eu posso acoplar os meus serviços a esse serviço de configuração. Mas aqui ele está inicialmente trabalhando com variável de ambiente, mas não é obrigatório. Se eu pegar esse serviço de configuração e jogar valores fixos lá, eles vão ser aplicados em toda a minha aplicação. Então, eu consigo fazer esse cara aqui ser um serviço global, que todos os outros serviços conseguem acessar, como eu posso fazer configurações locais em um determinado módulo. Eu vou querer ler de outro .env, por exemplo. Isso aqui é muito legal. Pensando também num lado aqui de organização do nosso projeto, se a gente fizer dessa forma aqui, vai estar ótimo.

**[04:09]** Aí eu chegaria aqui no meu controller, no meu teste de controller, por exemplo, e colocaria esse cara antes aqui. Mas pensando num nível que eu quero ler diferentes tipos de .env. A gente tem aqui um .env que é um processo de integração. Daqui a pouco eu vou ter um .env que vai trabalhar com testes end-to-end. E também nós conseguimos trabalhar com a validação dessas informações que estão entrando para poder configurar a nossa aplicação. Obviamente, isso aqui ficaria acoplado ao appmod, e a gente teria que ficar duplicando o código, que é o que a gente não quer. Então, na verdade, pessoal, o que a gente vai fazer é o seguinte. Nós vamos mais uma vez usar o .d para poder gerar um serviço nosso de config.

**[04:57]** Então, eu vou chamar ele de config. Beleza. Agora, ele vai colocar esse config aqui, que eu vou colocar ele para cima. Então, vamos tirar esse daqui. E não tem esse for-root. Esse serviço de config vai estender do configmod padrão do Nest. Então, aqui em cima, como eles têm o mesmo nome, eu tenho que fazer um import com eles. A gente vai importar do config. Aí eu coloco aqui configmod nest-configmod. Então, aqui a gente está estendendo no mod padrão.

**[05:44]** E aqui dentro eu quero trabalhar também, eu quero continuar trabalhando com essa nomenclatura. Eu vou utilizar o for-root, que é um método estático, que eu vou receber aqui configurações para manter a compatibilidade. Eu recebo um configmod options, que não é obrigatório eu passar nada. E aqui eu vou retornar o super.for-root para poder manter o que o próprio módulo já faz. E aqui nós vamos passar algumas opções. Primeiro, eu quero que esse cara seja global. A gente não vai precisar de configurações locais. Então, eu já vou ter um serviço global com todas essas configurações. Em questão de env, a gente vai passar aqui esse env.filepath, que vai ser um array.

**[06:35]** E aqui eu vou passar uma configuração, ele consegue ler vários envs, vários arquivos.envs. E o arquivo que vier mais em cima, ele tem precedência do que vier mais embaixo. Então, vamos supor que eu tenha aqui o env1 e o env2. Então, se eu tiver variáveis com o mesmo nome, vai prevalecer o que tiver mais em cima. Então, isso é legal. Por que isso aqui vai ser interessante? A gente pode chegar aqui e passar um caminho. Eu vou usar o join do próprio Node. Aí eu quero pegar o diretório que eu estou.

**[07:21]** Daria até para a gente poder colocar um process.cwd para poder pegar onde a gente está rodando. Aí eu posso pegar assim. Eu quero pegar a pastinha envs e justamente isso aqui que ele está me apontando. Só que o contrário vai ser .env.alguma coisa. Isso aqui vai permitir que a gente tenha um env, como o env.test, para ele poder fazer a leitura. E quando eu estou rodando com o Jest, o Node.env é uma variável que vai ter o valor teste. Então, ele teria aqui como teste. Quando a gente está em produção, esse Node.env vai para a prod.

**[08:08]** Então, poder ter um env de prod ou não ter nada, usar ali o próprio ambiente para poder colocar as variáveis de ambiente. O ponto é que também ele vai ter a precedência que ele vai usar aquele pacote de .env, tão famoso aí do Node. Se tiver a variável de ambiente já do próprio sistema, ela precede sobre a leitura do arquivo. Então, não interessa que lá em produção eu não vou ter esse env.prod, ele vai tentar e não vai conseguir, não vai acontecer nada. Mas eu posso duplicar essa linha e falar assim, olha, eu posso ter aqui .env.prod ou, olha, eu posso ter aqui também a leitura de um env comum para poder fazer essa mescla. Porque quando eu estiver rodando em dev, eu poderia criar só um .env ou poderia criar um env dev também que iria incidir aqui, mas aí ele vai tentar ler esses dois e mesclar essas configurações.

**[09:00]** Beleza. O que está faltando aqui? Ah, que a gente não colocou as configurações. Eu vou colocar o options aqui embaixo, esse options ali de cima. Na verdade, eu vou fazer uma coisa aqui em cima antes. Eu vou fazer uma desconstrução desse options e eu quero pegar aqui o env.filepath e o other options. Aí, a gente pode concatenar aqui embaixo com as outras opções que a gente não manipulou. E aqui no env.filepath, a gente poderia fazer aqui o seguinte código.

**[09:52]** Eu vou copiar, porque ele tem bastante símbolos aqui para a gente poder ganhar tempo. Isso é justamente isso aqui. Eu vou avaliar se o que eu tenho em env.filepath eu tenho alguma coisa nele. Então, se ele é um array. Se ele é um array, eu vou jogá-lo para cá. Então, ele vai ficar em cima das minhas próprias configurações. Ele é um array. Caso contrário, eu pego esse valor e jogo para cá, que ele seria undefined. Então, de uma forma ou de outra, a gente vai ter aqui undefined ou vai ter um valor que eu vou poder passar, que ele vai ficar antes dos outros dois e aí eu vou poder passar configurações de algum env que eu queira para poder sobrescrever os outros dois.

**[10:42]** Porque como eu defini o env.filepath, então a gente consegue definir e redefinir qualquer configuração e também acrescentar novas configurações aqui. Isso aqui vai ser muito legal exatamente porque agora eu vou chegar aqui, vou tirar esse config daqui. Então, eu tenho o meu config for root da mesma forma, mas agora ele já está preparado para a gente poder lidar com ambientes a partir de envs, mas também ele vai permitir que a gente defina as configurações de outras formas. Daqui a pouco, também, a gente vai entrar com validação aqui que vai ser bem legal e a nossa aplicação não vai carregar se as configurações estiverem inválidas.

**[11:31]** E aí, aqui no nosso controller, no teste do controller, na verdade, nós podemos chegar aqui e fazer um configmod for root. Cuidado a partir de agora que vão ter os dois nomes iguais, a gente poderia ter um nome diferente. Cuidado para importar somente o nosso. Às vezes, eu importo nas minhas aplicações o do Nest e aí dá alguma zica ali, ah, esqueci de importar o meu, beleza. Então, vamos dar uma olhada aqui nos testes. Ele já mostrou ali que deu ok, mas vamos olhar aqui. Também a gente não está usando nada das configurações, então continua muito simples.

**[12:16]** O configmod for root, ele incorporou todas as nossas necessidades ainda com os envs aqui. Ele já está fazendo a leitura do env. A gente consegue chegar aqui, vamos pegar, fazer um console.log de module.get.config.service, que é lá do pacote do Nest. Então, aqui ele vai mostrar as configurações, inclusive era para ele ler aqui, ele não leu, né? Será que eu coloquei o caminho errado? Até bom que a gente vê isso aqui. Passei aqui envs.

**[13:06]** Vamos pegar esse caminho aqui, dar uma olhadinha, só para ver se eu não errei nada. Ele está pegando o node app.envs.env.teste. Sim, ele está... Está certinho aqui, porque se a gente fizer um cat nesse arquivo, ele está mostrando ali as configurações. Vamos tentar pegar o dbVendor, que é uma das variáveis aqui no nosso teste. A gente pode fazer um get de novo para poder pegar uma variável específica dele.

**[13:54]** Vamos rodar de novo aqui. Eu tenho que fazer, na verdade, um console.dir, a gente conseguiu pegar o valor, então ele está lendo. Também, se eu quiser pegar outro valor ainda para fazer mais São Tomé ainda, dbHost, está vendo ali? A gente já conseguiu ler. Eu poderia ter um .change também de desenvolvimento, mas aí eu não posso deixar que o ambiente de desenvolvimento preceda sobre o de teste. Por isso que é bom a gente colocar justamente essa configuração aqui, que o que está mais em cima sempre precede do que está mais embaixo. A gente vai ainda fazer outras mudanças aqui para poder melhorar esse configmod.

**[14:40]** Então, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Criando módulo para banco de dados](../m10-integracao-com-nest-js/f344-m10-a09-criando-modulo-para-banco-de-dados.md) · [Validando valores das configurações](../m10-integracao-com-nest-js/f344-m10-a11-validando-valores-das-configuracoes.md) →
