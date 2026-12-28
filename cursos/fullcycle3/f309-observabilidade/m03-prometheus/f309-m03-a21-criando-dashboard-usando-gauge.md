---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 21
titulo: "Criando dashboard usando Gauge"
duracao: "03:51"
status: transcrita
conteudo_id: 7175
video_id: "8d04f72e-ce33-402b-8d76-243a5ab5c2bd"
temas: []
---

# Criando dashboard usando Gauge

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Ativando novo target no Prometheus](../m03-prometheus/f309-m03-a20-ativando-novo-target-no-prometheus.md) · [Adicionando painel Counter](../m03-prometheus/f309-m03-a22-adicionando-painel-counter.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente conseguiu gerar essas métricas, coletar as métricas e ficamos todos felizes, espero eu. Mas o grande ponto é que a gente quer fazer com que essas métricas possam ser vistas de uma melhor forma e uma grande forma que você provavelmente já aprendeu é trabalhando com o Grafana. Então vamos ver e ter a experiência de criar um dashboard no Grafana utilizando essas nossas métricas que a gente está enfiando agora para o Prometheus. Vamos nessa. Seguinte galera, eu vou chegar aqui na home do Grafana, legal? E eu vou pedir para criar um novo dashboard, vou adicionar um novo painel e a métrica mais fácil, que na minha opinião uma das métricas mais fáceis que a gente tem até agora aqui, é em relação à métrica do GAUD, que a gente tem quantos online users a gente tem. Então vou colocar aqui Visualization, GAUD, não está aparecendo nenhuma data ainda, nenhuma informação, e aqui que é a grande sacada, aqui a gente vai colocar aquela linguagem .ql. Então vou colocar GoApp, online users, aqui para mim.

**[01:12]** Prontinho, está aparecendo já essa parada. Agora o que eu vou fazer? Eu vou aqui nessas settings, eu vou mudar e colocar assim, online users, aqui pra mim. Show de bola aparecendo. Wesley, o que é esse cara aqui? O seguinte, a gente consegue setar thresholds, limites, valores, que quando vai atingindo cada limite a gente consegue fazer a mudança de cor, e isso é bem bacana. Vamos fazer essa mudança agora aqui. Eu vou clicar aqui em fields, e aqui na parte de thresholds a gente consegue trabalhar. Então eu vou fazer o seguinte, eu vou fazer com que a gente tenha um máximo 2000, eu vou fazer que até 1000, vou colocar aqui, até 1000 vai ser verde, aí até 1500, amarelo, e até 2000, usuários, a gente fica vermelho.

**[02:23]** Legal? Vou aplicar aqui pra gente, e prontinho galera, a gente está aqui com 925 caras, e quando ele vai chegando aqui, ele vai ficando amarelo. Vou colocar esse camarada aqui pra atualizar a cada 5 segundos, e ele vai ficar atualizando esse nosso dashboard, aqui na nossa aplicação de tempos em tempos. Então isso aqui galera, já é uma super informação, mas já é um super dado que a gente consegue trabalhar aqui de forma geral. Eu consigo inclusive ajustar aqui o tamanho que eu quero, que eu acho mais bacana e tudo mais. Vamos ver se em algum momento ele passa de 1600, alguma coisa aqui, pra gente ver ele atualizar essa informação até ficar no vermelho.

**[03:11]** Então a cada 5 segundos ele está pegando essa nossa informação. Então pessoal, esse aqui é um dos dashboards que a gente estava querendo, a gente tem um painel aqui, e a gente quer adicionar inclusive mais painéis pra gente conseguir trabalhar. Outro painel que a gente tem, no final das contas, que você já deve ter imaginado, é o painel de contador. No próximo vídeo a gente vai trabalhar com ele, e vamos fazer algumas brincadeiras pra gente conseguir se ligar. Maravilha? Um grande abraço aí, e até o nosso próximo vídeo!

---

← [Ativando novo target no Prometheus](../m03-prometheus/f309-m03-a20-ativando-novo-target-no-prometheus.md) · [Adicionando painel Counter](../m03-prometheus/f309-m03-a22-adicionando-painel-counter.md) →
