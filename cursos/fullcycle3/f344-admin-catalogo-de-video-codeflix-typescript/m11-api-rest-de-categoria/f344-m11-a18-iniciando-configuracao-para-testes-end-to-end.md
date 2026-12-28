---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 18
titulo: "Iniciando configuração para testes end to end"
duracao: "12:36"
status: transcrita
conteudo_id: 11758
video_id: "db217cbb-98c1-45c9-bcb9-03fed20c635a"
temas: []
---

# Iniciando configuração para testes end to end

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Tratamento erros de not found e validação de domínio](../m11-api-rest-de-categoria/f344-m11-a17-tratamento-erros-de-not-found-e-validacao-de.md) · [Sobre end to end no Nest.js](../m11-api-rest-de-categoria/f344-m11-a19-sobre-end-to-end-no-nest-js.md) →

## Transcrição

**[00:00]** Salvez, beleza? Continua a nossa saga aqui no nosso CodeFlix, assistindo o catálogo. Agora vamos para os testes end-to-end e o que nós temos que pensar em relação a esse tipo de teste é que nós estamos no topo da pirâmide, né? Lembrar daquele diagrama ali, aquela pirâmide que a gente viu lá no começo do curso, que cada vez mais que a gente vai subindo na pirâmide nós vamos, obviamente, ter menos testes, né? A quantidade vai ser menor em relação aos mais numerosos testes de unidade que a gente tem, mas esses testes, eles vão ser mais custosos para poder desenvolver, para poder executar, porque a gente está testando o software inteiro, porque end-to-end significa de ponta a ponta. Nós estamos começando o mais próximo possível do usuário, e no caso da nossa API Resting, não tem nenhuma interface para poder ser manipulada, nós temos apenas as chamadas HTTP que vão acontecer ali, mas a diferença crucial para os testes de integração ali do controller é que no teste end-to-end nós vamos levantar a aplicação inteira, porque apesar de eu testar somente ali a categoria, mas a gente quer ver o funcionamento da categoria com o restante do sistema.

**[01:28]** Então, nessa aula, eu quero já deixar algumas informações definidas para que a gente entenda como que funciona essa questão de teste end-to-end no Nest. Vamos começar aqui pelo package JSON. Nós já temos um script para poder rodar os end-to-ends, então ele aponta lá para a pastinha teste, que é essa aqui, então o Nest separa os testes end-to-end totalmente aqui da pasta source. Inclusive ele tem um arquivo de configuração que é esse JSON aqui. Eu não quero trabalhar com o JSON, prefiro trabalhar com o arquivo TS. A gente pode chamar ele de config.ts que vai ficar melhor.

**[02:18]** Aí aqui eu posso fazer um export. Se eu fizer um export inclusive a gente até não... Eu vou copiar essa mesma forma aqui do que o Dias está fazendo, fortemente tipado, porque vai ser melhor. A gente importa o config aqui. Está certinho. Ao fazer o alinhamento ele tira, fica sem as aspas, fica bem melhor. Faz o default export aqui. Então isso aqui melhora a nossa manutenção.

**[03:04]** Mas de qualquer forma, só para poder deixar explícito aqui, eu quero deixar que a cada teste os mocs vão ser equipados. A gente vai ter o rootdir apontando para a raiz. Aqui os testes sempre esse arquivo ele sempre vai pegar o e2e-spec. É assim que a gente vai trabalhar. Aqui eu posso colocar os oswc barra jest. Além disso, o rootdir está certo, teste environment node, e aqui os arquivos como módulo.

**[03:58]** Mas esse aqui não tem nem necessidade. Eu vou tirar. Em outro arquivo de configuração nós não ativamos que o teste environment está como node e o coverage a gente já pode deixar aqui depois a gente vai usar isso. A pasta de cobertura eu não vou criar agora, se bem que o módulo aqui está em justinha, então eu vou deixar. Aí eu ganho o coverage pra cá. Beleza.

**[04:44]** Aí agora eu tenho que chegar aqui e passar um arquivo de configuração diferente, vai ser ponto config.ts Vamos rodar esse testinho. Como é que é o 2e? Pronto. Aí ele deu um erro aqui que é normal do super test, que é a lib que a gente já viu ela operando ali com as últimas aulas ela vai levantar um servidor com o node e permite que a gente faça ali as requisições e já tem vários métodos lá pra poder fazer as sessões das nossas expectativas.

**[05:44]** Beleza. Eu não estou preocupado exatamente com aquele erro ali. Estou preocupado com um detalhe. Porque nós estamos separando os ambientes da nossa aplicação via as variáveis de ambiente. O nosso config lá já pega aqui esses vários envs. Então eu tenho um env pra testes de unidade e de integração, um env pra desenvolvimento e seria interessante ter um env pra e2e. Então vamos pegar aqui esse carinha e passar um e2e aqui nele. E como a gente está querendo testar o mais próximo possível também de como seria eu usar dessa aplicação aqui nós vamos utilizar a conexão com o MySQL.

**[06:42]** Nós temos o nosso banco de dados com o tempfs que vai agilizar a leitura e escrita, porque tudo vai acontecer na memória RAM. Só que a conexão aqui é só DB. Tomar cuidado com isso. O restante das coisas estão ok. Então eu vou acabar criando um env de exemplo que fica aqui também como exemplo de e2e e o env env2e fica ignorado pra quem estiver rodando o projeto definir como quiser.

**[07:28]** Mas a questão é que mesmo a gente rodando esse e2e a gente rodando esse carinha aqui aquele node env que nós estamos utilizando lá no configmod ele vai estar aqui como teste. Então ele vai apontar pra esse env de teste aqui que vai colidir, vai conflitar com os nossos interesses. Eu quero que ele aponte pro e2e. Então nesse caso a gente vai fazer ou a gente vai forçar uma configuração aqui do Jest. Nós vamos colocar aqui um Jest setup, vai ficar dentro da pasta de teste. É uma configuração muito simples. Eu acesso o processo env eu acesso o processo env e vou falar que o node env vai ser e2e e nós vamos chamar esse arquivo aqui na configuração do Jest.

**[08:32]** A gente pode chamar ele no setup files after env pra que esse env fique ali disponível corretamente. Por isso que é bom ter o autocomplete. E como eu já estou dentro da pasta teste, não preciso colocar esse teste aqui. Beleza. O que importa aqui pra nós se bem que agora esse super teste aqui como a gente usou vamos pegar shared module a gente tem aqui a parte do testinho inclusive eu tenho até que consertar isso eu não tinha visto na última aula vou colocar isso aqui como filters deixa eu colocar do not found o super teste é só a gente importar o request diretamente que ele vai funcionar, não precisa fazer ali o wildcard, então show de bola ...

**[09:44]** aqui ele deu um erro 400, mas o que interessa aqui pra gente é fazer um console.log aí aqui vamos passar o process env node env e aqui tem um detalhe que eu vou falar pra vocês sobre o modo watch isso é importante vamos ver se ele mostrou, está certinho ali, então ele vai carregar as informações corretamente é inclusive esse modo normal, acho que ele não tem o modo watch, né a gente pode até criar um novo aqui aí poderia ser a gente já tem aqui em cima o watch poderia criar aqui com o modo watch aí passo aqui o watch pronto então se eu chegar aqui no arquivo e salvar ele vai rodar de novo agora eu tenho que tomar cuidado tá vendo que eu tô fazendo um save no main e ele não consegue pegar porque como a gente tá numa pasta diferente, a configuração do gesture

**[11:24]** tá apontada pra cá então ele só vai fazer o watch quando você fizer um save no teste, então é um pouquinho diferente do que a gente tá acostumado já deu certo aqui e ele deu 404 porque nós excluímos aquele controller então não tem mais aquela rota padrão que mostra aquele hello world, então tá certo ele retornar um 404 como resultado que ele mostrou aqui então essa configuração básica que a gente precisa pra poder rodar os testes, ver o nosso env pra E2E às vezes eu posso querer executar com o SQLite pra ser mais conveniente ali, que eu tô desenvolvendo depois eu executo com o MySQL mas eu preciso de ter isso separado do meu env convencional então aquela configuração que a gente fez aqui no configmod não tem que mexer nela ela já tá preparada ali se vira e o node env pra ele ser diferente, pra ele poder ler outro arquivo, então pessoal agora eu vou mandar ver nos endpoints pra gente poder fechar essa parte aqui da categoria então é isso aí e até a próxima

---

← [Tratamento erros de not found e validação de domínio](../m11-api-rest-de-categoria/f344-m11-a17-tratamento-erros-de-not-found-e-validacao-de.md) · [Sobre end to end no Nest.js](../m11-api-rest-de-categoria/f344-m11-a19-sobre-end-to-end-no-nest-js.md) →
