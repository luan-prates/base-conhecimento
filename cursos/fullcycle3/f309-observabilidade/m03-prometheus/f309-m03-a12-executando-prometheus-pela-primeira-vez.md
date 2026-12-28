---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 12
titulo: "Executando prometheus pela primeira vez"
duracao: "06:22"
status: transcrita
conteudo_id: 7162
video_id: "271b4fb1-25af-444b-9581-4444fc5f0eca"
temas: []
---

# Executando prometheus pela primeira vez

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Tour no prometheus.io](../m03-prometheus/f309-m03-a11-tour-no-prometheus-io.md) · [Visão geral do dashboard padrão](../m03-prometheus/f309-m03-a13-visao-geral-do-dashboard-padrao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou a hora de a gente começar a ver um pouco de código, instalar o Prometheus para ver como que essa parada funciona no dia-a-dia, fechou? Então o que eu vou fazer agora aqui pra vocês? Eu vou compartilhar um Docker Compose, um arquivo do Docker Compose para a gente subir os containers, tanto do Prometheus quanto do Grafana, porque eu quero mostrar alguns pontos para vocês aí que são bem importantes. Então vamos lá, meu povo! Seguinte, eu estou aqui no meu Docker Compose, tá? E nesse meu Docker Compose eu tenho dois camaradas aqui. Um cara é o Prometheus e o outro cara é o Grafana.

**[00:45]** Nesse momento a gente vai focar somente no Prometheus, que é o camarada que vai pegar as métricas e tudo mais. O Grafana é o sistema que vai trabalhar com a gente para a disponibilização dos dashboards, legal? Somente para você saber, eu já dei um Docker Compose app-v e agora eu consigo ver que tanto o Prometheus quanto o Grafana estão rodando, legal? Mas tem um detalhe aqui que eu preciso que você entenda para você se ligar. Eu não sei se você percebeu, mas aqui no Prometheus eu tenho um volume compartilhado e eu tenho um comando também aqui. O que isso significa? Significa o seguinte, que eu estou compartilhando um arquivo chamado prometheus.yml, que está na minha máquina e eu vou substituir esse prometheus.yml que está na minha máquina. Quer dizer, eu vou substituir usando esse cara o prometheus.yml que está lá no container. É isso mesmo, ou seja, o prometheus.yml padrão que vem lá no container está sendo substituído pelo meu prometheus.yml que está no meu computador. Por quê? Porque é através desse arquivo que a gente segura esse camarada aí para que ele possa fazer as consultas, as buscas e tudo mais. Maravilha? Então esse aqui é um ponto. E o outro ponto aqui é o seguinte, esse comando --config.file com o

**[02:28]** barra etc barra prometheus barra prometheus.yml, o que ele faz aqui no final das contas, ele simplesmente fala que o arquivo de configuração do prometheus é esse cara que a gente está passando. Então no final das contas, o que vai fazer é o seguinte, o prometheus vai subir e ele vai utilizar esse prometheus.yml aqui rodando. E agora chegou a hora de eu te mostrar, que inclusive já está aberto aqui, o meu prometheus.yml para você dar uma zoiadinha nele, ele está super padrão aqui pra gente. Então vamos lá. Primeira coisa aqui pra você ver, que ele tem aqui configurações globais. O que são configurações globais? Que elas vão ser utilizadas caso a gente não especifique ali em determinados casos de uso que a gente vai trabalhar. Legal? Então basicamente o que ele vai fazer? Ele tem aqui o scraping interval, que significa que a cada 15 segundos, por exemplo, é aonde ele vai pra baixar. Legal? Então aqui é 15 segundos, ele está colocando. Se eu não colocar nada, o padrão é um minuto. Legal? E aqui é o evaluation rule, que ele vai ficar verificando se teve alguma mudança nas regras que a gente vai trabalhar no prometheus, para que se tiver alguma mudança, o que vai acontecer, ele vai fazer essa verificação a cada 15 segundos. Legal? Aqui são os rules files, que a gente não vai utilizar agora. Aqui está a parte do alert manager, que é onde a gente faz

**[04:08]** as configurações do alert, onde a gente não vai trabalhar agora também. E eu quero que a gente foque nesse scrape config. Tanto que nesse scrape config é onde a gente configura o que? Os nossos jobs. Então vamos se ligar no seguinte, quando eu estou usando um scrape config aqui, eu vou setar um job, e esse job no final das contas, ele vai ter targets. Então eu vou colocar aqui um job chamado prometheus, eu vou falar que o scraping interval dele é a cada 5 segundos, se eu não colocar nada vai ser 15, porque aqui está o global. E aqui o static config, eu vou falar o seguinte para ele, olha, o target que você vai utilizar para buscar esse cara aqui, é o localhost 2.9090. O que eu estou dizendo aqui para ele? Você vai acessar você mesmo, e você vai pegar as suas próprias métricas. Ou seja, a gente vai ter o próprio prometheus monitorando ele mesmo. É basicamente assim que vem as nossas configurações. Então é dessa forma que os arquivos, o .yaml aqui, ele vai trabalhar para nos ajudar a fazer todas essas verificações. Com isso de pé, a gente consegue trabalhar. E quando nós quisermos monitorar as nossas próprias aplicações, a gente vai criar um novo job aqui, vai passar qual é o target dela, e aí o que vai acontecer simplesmente, ela vai começar a fazer o

**[05:53]** scrape da nossa aplicação e pegar as informações. Fechadíssimo pessoal, no próximo vídeo o que nós vamos fazer, a gente vai ver essa parada funcionando, a gente vai ver ali a administração do prometheus, vai conseguir verificar essas informações, a gente vai ver essas métricas e entender tudo isso que a gente acabou falando. Maravilha? Um grande abraço para você, tudo de bom e até o nosso próximo vídeo.

---

← [Tour no prometheus.io](../m03-prometheus/f309-m03-a11-tour-no-prometheus-io.md) · [Visão geral do dashboard padrão](../m03-prometheus/f309-m03-a13-visao-geral-do-dashboard-padrao.md) →
