---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 10
titulo: "Usando a ferramenta online do Docker Scout"
duracao: "08:35"
status: transcrita
conteudo_id: 16709
video_id: "ae624cb1-4aa2-429e-af5d-b25078285674"
temas: []
---

# Usando a ferramenta online do Docker Scout

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Listando vulnerabilidades pelo CLI de forma resumida](../m08-docker-scout/f405-m08-a09-listando-vulnerabilidades-pelo-cli-de-forma.md) · [Recomendações automáticas de correções](../m08-docker-scout/f405-m08-a11-recomendacoes-automaticas-de-correcoes.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos trabalhar com a ferramenta do Docker Scout Online, que é o scout.docker.com. Eu já tinha apresentado essa ferramenta aqui no curso e ela permite integração com registries para que ela escaneie de forma automática as imagens e nos dê várias informações relevantes e estatísticas, gráficos, Então, aqui nós conseguimos gerenciar também as vulnerabilidades, mas de uma forma centralizada. Conseguimos ver todas as imagens que estão sendo escaneadas, as suas vulnerabilidades, os detalhes das CVIs e etc. Em Integrations, podemos ver várias opções de integrar o Docker Scout com o próprio Docker Hub, Azure Container Registry, Elastic Container Registry da Amazon, Também a parte de CI com Azure DevOps, SQL CI, GitHub Actions, GitLab e Jenkins. Aqui poderíamos rodar o Docker Scout no processo de integração contínua. Além de Realtime Updates, temos já a integração com Slack, mas em breve.

**[01:19]** será lançado um hook genérico para que você integre com qualquer plataforma que você queira e também com o Microsoft Teams. Isso aqui é interessante porque à medida que seja escaneado, que não seja encontrada vulnerabilidade ou o que seja, pessoas podem ser notificadas através dessa parte fora, que é possível integrá-lo com o GitHub. Em breve terá Bitbucket e GitLab, para que você consiga rodar isso através do repositório que você tem, e várias outras possibilidades, como o Sonar Cube, que é muito legal, e ferramentas de desenvolvimento. Nós já vimos as duas, mas tem-se o planejamento para poder fazer integração com Eclipses, ferramentas da JetBrains, como o IntelliJ, e o VS Code.

**[02:12]** Vou deixar a documentação da Docker também aqui na parte de Docker Scout Integrations. Tem muita coisa sobre como realizar essa integração. Vamos usar como referência para essa análise online o repositório argentinaluis.nest.js, que já estava sendo utilizado. Nós já tínhamos brincado de várias maneiras. Aqui na parte de Settings, Podemos ativar o Docker Scout. É uma das formas de fazer isso. Basta marcar Docker Scout Image Analysis e ele vai fazer essa análise integrando aqui com esse painel que nós estamos. Aí ele vai demorar alguns minutinhos porque você vai ter várias imagens, enfim.

**[03:06]** A questão é que você precisa ficar atento ao seu plano. Eu já tinha falado disso lá atrás. Se você tem um plano básico, ele vai permitir que você faça essa configuração em apenas um repositório. Aí ele analisa todas as imagens daquele repositório. A cada plano, melhor, ele vai te dando opções até chegar no PRO ou no BUSINESS que você tem repositórios ilimitados. Não importa se está no docker hub ou se está em outro lugar. Também podemos fazer a ativação através do docker scout repo enable passando o repositório. Uma vez que você esteja logado, obviamente, então ele vai fazer habilitação. Vamos aguardar o resultado. Pronto, está habilitado. Agora, ao recarregar, porque eu não tinha feito o save, ele já está com o repositório sendo analisado. Então, ele vai pegar todas as tags que estão presentes e fazer análise. Inclusive, já tem aqui um health score que será atribuído a ela exatamente porque o meu plano é um plano PRO então eu tenho essa disponibilidade tá o health score somente para quem tem esse plano PRO mas é importante conhecer essa possibilidade porque mesmo que você não tenha o plano PRO agora pode ser que em algum momento você tenha então é necessário entender o que a docker está fazendo com ele mas nós vamos falar com calma depois

**[04:55]** Aqui agora em Images, daqui a pouco vai aparecer o NestJS, porque ele demora um pouco para poder fazer análise, então vamos aguardar um pouco. Depois dele ter terminado o trabalho, temos aqui a mesma assinatura que nós já tínhamos visto no terminal, e também através do docker desktop, com as mesmas vulnerabilidades, e ele ainda atribuiu um health score de, então essa imagem está muito ruim. A tag que tem esse SHA256 é de assinatura que nós já tínhamos feito, não vai ser analisado, então não vai ter nenhuma vulnerabilidade. E essa 01, eu não lembro se eu tinha feito alguma coisa com ela, mas também ele não conseguiu fazer a análise. O que importa é essa latest que está aqui. Ao clicar nela, Nós temos as layers da imagem com as devidas análises, como nós já tínhamos visto a mesma interface do Docker Desktop. Aqui também nós já temos o NestJS. Ao clicar, temos um painel um pouco parecido, mas aqui é específico para analisar essas vulnerabilidades. Logo de cara, ele mostra as informações da imagem, as vulnerabilidades encontradas, e o health score, depois nós vamos falar sobre essa parte que ela é muito importante, mas aqui são as políticas que ele vai analisar, não somente as vulnerabilidades, para poder determinar esse score. E a imagem está muito ruim mesmo, é D.

**[06:35]** não poderia estar pior. Em image layers temos aquele mesmo painel com as camadas, tem a imagem base que está aqui e as vulnerabilidades que ele encontrou. Então nós já tínhamos até brincado com esse painel. Se nós quisermos ver detalhes sobre a CVE é porque a minha interface aqui não está muito contribuindo por conta do Zoom que eu faço para poder transmitir a aula, mas nós podemos ver mais detalhes sobre a CVI. Aí, no próprio painel, nós teremos uma lista das distribuições que estão sendo afetadas, mais detalhes sobre essa CVI. Podemos...

**[07:23]** até listar aqui todas as imagens que são comprometidas por essa CV, eu posso estar com vários repositórios, ele listaria aqui, eu consigo fazer toda a gerência por ele. É o melhor, é o painel mais detalhado que nós vamos ter em relação às vulnerabilidades. E aqui na parte do overview, temos informações estatísticas sobre esses escaneamentos. Aqui ele concentra mais nessa parte das policies, que inclusive você tem que ter um plano próprio para poder trabalhar com essa parte mas aqui embaixo ele acaba mostrando as vulnerabilidades num gráfico, nos últimos dias, quantas foram críticas altas, médias, enfim, ele mostra algumas informações importantes aqui no overview que servem para que a gente entenda o que está acontecendo ao longo da produção das imagens que estão vindo para os registros em si. Então, é uma ferramenta essencial se você quer, de fato, gerenciar as vulnerabilidades das suas imagens.

---

← [Listando vulnerabilidades pelo CLI de forma resumida](../m08-docker-scout/f405-m08-a09-listando-vulnerabilidades-pelo-cli-de-forma.md) · [Recomendações automáticas de correções](../m08-docker-scout/f405-m08-a11-recomendacoes-automaticas-de-correcoes.md) →
