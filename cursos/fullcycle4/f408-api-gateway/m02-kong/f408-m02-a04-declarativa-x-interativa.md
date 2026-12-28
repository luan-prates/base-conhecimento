---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Kong"
aula: 4
titulo: "Declarativa x Interativa"
duracao: "09:02"
status: transcrita
conteudo_id: 16230
video_id: "aead00fb-0fb0-4f18-85bf-53e95884a915"
temas: []
---

# Declarativa x Interativa

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Kong](f408-m02-kong.md)

← [Plugins](../m02-kong/f408-m02-a03-plugins.md) · [Banco de dados](../m02-kong/f408-m02-a05-banco-de-dados.md) →

## Transcrição

**[00:00]** Fala pessoal, seja bem-vindo novamente à nossa aula aqui sobre configuração do API Gateway utilizando o Kong. Hoje a gente vai estar batendo um papo sobre a configuração declarativa versus imperativa. Alguns conceitos básicos quando a gente fala da configuração declarativa, eu vou estar abrindo aqui dois arquivos. Aqui é o nosso Kong, o YAML que a gente vem trabalhando ao longo do nosso laboratório, então a gente tem toda a marcação utilizando o YAML, mas também é possível estar utilizando o JSON, então a gente consegue estar trabalhando com dois arquivos. E por que isso é uma configuração declarativa? Através de um arquivo a gente consegue declarar qual é o estado desejado do Kong.

**[00:49]** E aí utilizando essas duas extensões que ele tem suporte. Então o Kong vai estar utilizando uma estrutura que a gente chama de DBLESS. Que seria sem banco de dados. Só que isso tem um contraponto. sem banco de dados. Só que isso tem um contraponto, porque cada alteração que a gente realiza, toda a configuração é carregada de uma vez. Ou seja, se eu alterei só um path aqui da minha configuração, ele vai substituir todas as outras também. Então, isso pode acarretar em um certo risco. Uma configuração errada, o arquivo está em uma formatação errada, e isso pode gerar uma certa indisponibilidade. Por que a gente utilizou o YAML no nosso workshop?

**[01:36]** Eu acredito que seja uma síntese um pouco mais amigável de fazer a leitura, então a gente consegue através dele de orientação ter uma estrutura mais amigável de fazer a leitura, então a gente consegue através dele de identificação ter uma estrutura mais amigável, mas se você preferir o JSON nada impede de você tá utilizando, lembrando de você alterar a extensão lá no seu arquivo do Docker Compose para estar subindo. Então esse é um exemplo do que a gente vem trabalhando com o Jason e esse aqui com o Kong Além disso, a gente também está fazendo uso da declaração imperativa Qual que seria a declaração imperativa? Ela já modifica as configurações do banco de forma incremental, através da API de administração.

**[02:26]** Então, lembra quando a gente teve o nosso serviço e a gente foi e expôs uma porta lá, o 8.001? Melhor, né? Vamos estar aqui no nosso serviço. Estamos aqui no nosso diretório, né? Eu vou fazer o Docker Composer novamente e vamos estar simulando um cenário como se fosse o DBLS. Lembrando que eu não alterei o banco, que ainda está desligado, mas só para ilustrar como seria essa comunicação imper imperativa então é por exemplo poderia chamar aqui uma rota lá da nossa administrativa fazendo um post nessa nessa rota local hoje dois pontos 8 mil e um barras serviços que vai ser nossa configuração de serviço. O data, nesse caso que vai ser http://api marvel comics.com e vou dar um enter bom é aqui no caso ele deu esse erro né not allowed porque a gente não tem o banco configurado.

**[04:06]** A gente vai estar vendo isso na próxima aula. Mas a configuração imperativa seria isso, através dessa API de administração. Então, ela vai utilizar ali o Postgre ou Cassandra como banco de dados do Kong. E ele é principalmente ideal quando a gente está falando de usos dinâmicos e integrações com pipelines, então a partir do momento que você tem um workflow, que você faz integração com esteiras, você está utilizando essa estratégia para facilitar e manter um melhor controle de versionamento então trazendo até uma imagem comparativa quando a gente olha aqui os aspectos da declarativa imperativa Então quando a gente está falando de persistência O arquivo pode até ser versionado através de um Git, por exemplo E já na imperativa você tem esse versionamento através do banco, essa persistência Você tem facilidade de automação, aqui a gente fala que é alto, porque você tem a parte de infra-resa-code quanto a parte de GitOps.

**[05:13]** Quando a gente faz o uso da API Imperativo, você tem uma média, porque a gente classifica ali por conta de script ou ferramentas externas que precisam te auxiliar para você fazer essa construção. Atualizações parciais, no caso da declarativa não existe esse suporte, porque como ele vai fazer o carregamento do arquivo todo novamente, então você corre um risco de indisponibilidade e de não conseguir aplicá-lo, se no caso ele te deixa errado. de não conseguir aplicar, se no caso ele te deixa errado. No caso da imperativa, não tem reinício, as alterações ali já são imediatas, conforme você fizer a aquisição, ele já vai aplicar. É o recarregamento em produção, como a gente comentou, vai requerer o reinício ou o recarregamento manual do arquivo.

**[06:07]** Já na API de forma imperativa, você não tem reinício alterações imediatas, então uma grande vantagem. Quando a gente fala ali do qual que é o ambiente ideal, a declarativa recomendada mais ali quando você já tem ambientes estáticos, que não vai sofrer nenhum tipo de alteração ou que sejam muito controlados você tem um procedimento operacional que garanta que não não haverá nenhuma disponibilidade nessa tem um controle saudável e nem criativa normalmente quando você tem um ambiente mais dinâmico com o que ele se a sítio e diversas outras abordagens e pode estar utilizando através da pe então assim conjunto de boas práticas. Use a configuração declarativa quando você tiver ali uma estrutura como código, um terraform da vida, que te ajudaria bastante na aplicação e o Git ali, para você ter o controle de versões, fazer até possíveis rollbacks de diversões.

**[07:08]** Use de forma imperativa através da pedia de administração do Kong. Quando você tiver integração com portais de desenvolvedores, operações dinâmicas via pipelines, quando a necessidade das alterações de recaimento sejam imediatas você não necessite de um reiniciamento do gateway seria o mais adequado por fim existe uma ferramenta do próprio Kong eu vou estar abrindo aqui um novo navegador para mostrar para vocês que é o deck.cong. Ele é uma ferramenta bem bacana que você vai estar fazendo a instalação e você consegue executar alguns comandos, como exportar configurações do próprio Kong, seja ele por arquivo, seja para aplicar patches, fazer merge, então ele é uma ferramenta que vai te auxiliar no dia a dia.

**[08:19]** Então vale a pena também dar uma olhada, no caso, eu não fiz uso dele, pra simplificar mais o... os nossos laboratórios, mas fica a dica pra você tá explorando o uso da ferramenta. Então, aqui na própria documentação você consegue fazer o download tanto dos binários, né? Então, tem pra Mac, Linux e... e outros tipos de sistema. Caso você queira utilizar aqui com... no Docker. Você consegue também estar fazendo aqui a configuração para fazer o uso dele. Fechou? Então por essa aula é isso. Espero que te veja na próxima aula. Forte abraço e até mais.

---

← [Plugins](../m02-kong/f408-m02-a03-plugins.md) · [Banco de dados](../m02-kong/f408-m02-a05-banco-de-dados.md) →
