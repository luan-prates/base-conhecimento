---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Asimov Associates – WebApp para gestão de escritório de advocacia"
aula: 1
titulo: "Introdução ao Asimov Associates"
duracao: "03:41"
status: transcrita
conteudo_id: 1649
video_id: "09a8b048-792d-4f10-a3b6-815a10075555"
temas: []
---

# Introdução ao Asimov Associates

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Asimov Associates – WebApp para gestão de escritório de advocacia](da29-m10-asimov-associates-webapp-para-gestao-de.md)

← [Callbacks e configurações finais](../m09-nyc-sales-dashboard-de-vendas-de-imoveis/da29-m09-a03-callbacks-e-configuracoes-finais.md) · [Index – Asimov Associates](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a02-index-asimov-associates.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Bom dia, boa tarde ou boa noite, dependendo do horário que você estiver assistindo. Sejam bem-vindos a mais um projeto construído aqui pelo pessoal da Asimov, mais especificamente esse foi construído por mim. Nessa primeira aula, o que eu vou mostrar para vocês? Esse projeto é um pouquinho mais avançado e eu quero que vocês que estejam assistindo saibam disso, porque vai ter gente que vai ter caído aqui de paraquedas. Então, é importante que você veja alguns outros projetos, que eles passam com mais calma sobre layout, sobre DBC, sobre o próprio dash. E é importante que vocês vejam esses projetos antes que venham para esse, porque se eu for mastigar muito cada linha desse projeto, ele vai ficar com 12 horas. E agora eu estou começando a gravar e eu nem sei em quantas horas vai ficar, mas eu sei que é um projeto extenso. Então vamos lá, quais são os diferenciais desse projeto? Nesse projeto, a gente vai trabalhar com algumas coisas que elas se atrelam mais ao mundo real, digamos assim, a gente vai trabalhar com uma base de dados e a gente vai criar também um CRUD.

**[00:53]** Um CRUD é uma estrutura onde você pode criar, ler, deletar e editar dados, que é Create, Read, Update e Delete. Então, eu vou dar uma passada agora para vocês verem o visual do projeto, vocês vão entender melhor o que eu estou falando, mas a princípio é um projeto que simula uma associação de advogados. Então vamos aqui para a tela rapidinho que vocês vão entender um pouquinho melhor. Como vocês podem ver, aqui é o projeto já finalizado. Aqui a gente tem a nossa esquerda, a sidebar, que é onde a gente cria o nosso menu. Aqui é a página inicial, aqui é onde a gente pode adicionar os processos. Aqui tem alguns drop-downs, você pode escrever uma observação sobre os processos. Aqui tem alguns seletores a mais, você pode selecionar data, dizer se o processo está concluído, se ele foi vencido, quem é o advogado responsável, o nome do cliente, o CPF do cliente, o número do processo e o local físico desse processo.

**[01:47]** Pode salvar ou cancelar, eu vou cancelar aqui só para a gente continuar nossa aula. Pode também ver quais advogados estão registrados nesse nosso cadastro ou você pode inserir um novo advogado, inserindo os dados OAB, inserindo o CPF e inserindo o nome desse advogado. Aqui em cima a gente tem um cardzinho bem básico contendo alguns filtros que vão filtrar o nosso DataFrame para gerar, aqui na direita, os cards desses processos. Dentro desses cards de processos, você consegue ver todos os processos que envolvem os filtros que foram relacionados aqui na esquerda. Por exemplo, se eu só quiser ver os processos que envolvem o advogado Rodrigo Pires Nuzlotte, que no caso sou eu, você clica aqui, ele te dá as informações do Rodrigo Pires Nuzlotte e te dá os três processos que foram encontrados, beleza? Então, pessoal, é importante relembrar, todos esses dados, tanto quem são os advogados, quais são os processos, quais são os dados desses processos, eles estão sendo salvos em uma Database, que é basicamente uma forma de armazenar o que a gente fazia antes com os arquivos .csv, que a gente fez em alguns projetos anteriores.

**[02:49]** Só que você pode pegar essa Database e botar em uma nuvem, botar em um servidor externo, que assim você ou mais pessoas podem acessar esse tipo de dado. Ele deixa de ser estático, ele deixa de ser único dentro do computador. E assim você começa a ver um projeto com uma cara a mais de mundo real. E o outro ponto é que você pode editar todos esses dados que estão entrando nessa base de dados. Então, se você criou, por algum acaso, o cadastro do advogado Rodrigo Pires Nuzlotte com nome errado, você pode ir lá e editar. Se ele saiu da empresa, você pode deletar o nome dele do servidor. Ou, se entrou um novo advogado, você pode criar um novo advogado dentro do seu servidor. Basicamente é isso. Nas aulas seguintes, a gente vai ver um pouquinho mais sobre o layout, como é que a gente construiu a sede de bar, o card dos filtros, o fundo com uma cor diferente. E tudo isso vai ser explicadinho com calma, mas não com tanta calma quanto os projetos anteriores.

**[03:37]** Então, te vejo na próxima aula. Valeu.

---

← [Callbacks e configurações finais](../m09-nyc-sales-dashboard-de-vendas-de-imoveis/da29-m09-a03-callbacks-e-configuracoes-finais.md) · [Index – Asimov Associates](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a02-index-asimov-associates.md) →
