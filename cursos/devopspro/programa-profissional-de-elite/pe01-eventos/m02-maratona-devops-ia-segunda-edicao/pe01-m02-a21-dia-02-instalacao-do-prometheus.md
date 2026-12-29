---
tipo: aula
curso: "Programa Profissional de Elite"
disciplina: "Eventos"
modulo: "Maratona DevOps + IA - Segunda Edição (Novembro de 2025)"
aula: 21
titulo: "Dia 02 - Instalação do Prometheus"
duracao: "10:05"
status: transcrita
conteudo_id: 1373
video_id: "13f76599-36bf-4956-a0d2-192eb848943b"
temas: []
---

# Dia 02 - Instalação do Prometheus

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Eventos](../pe01-eventos.md) › [Maratona DevOps + IA - Segunda Edição (Novembro de 2025)](pe01-m02-maratona-devops-ia-segunda-edicao.md)

← [Dia 02 - Introdução a Observabilidade](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a20-dia-02-introducao-a-observabilidade.md) · [Dia 02 - PromQL](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a22-dia-02-promql.md) →

## Transcrição

**[00:00]** Então vamos começar aqui a trabalhar com o Prometheus, beleza? Eu tenho aqui um arquivo, deixa eu pegar aqui ó, eu tenho aqui o Notion com um arquivo aqui em formato YAML, deixa eu pegar ele aqui, pegar ele aqui, eu tenho um arquivo aqui em formato YAML com a instalação do Prometheus e do Grafana, tá? Deixa eu pegar esse carinha aqui, ó, beleza. Vamos lá. Vou pegar ele aqui. Vou botar aqui no meu projeto. O meu VS Code. Vou pegar ele aqui. Eu tenho aqui o meu arquivo de instalação do Prometheus e do Grafana, mas esse cara aqui é para ambiente de desenvolvimento.

**[00:54]** Ele é para o ambiente de estudo. Não utilizem esse cara aqui para um ambiente de produção. Ele não é preparado, ele não é pronto para um ambiente de produção. Ele é feito para ambiente de desenvolvimento, para ambiente de teste e ambiente de estudo, ok? Não utilizem em produção. Mais uma vez, não utilizem esse cara em produção. Existem outras formas de você instalar o Prometheus utilizando o Helm e outras formas para você colocar em produção, beleza? Então vamos lá. Vou abrir aqui. Cubictr, apply, "-f", aqui, Prometheus, manifestos, aplico.

**[01:49]** ele vai fazer aqui o deploy para mim. Então aqui, ele criou aqui tudo. Vamos só dar uma olhada rapidinho aqui no meu manifesto. Vamos só dar uma olhada aqui no manifesto rapidinho. Se você olhar aqui, tem vários componentes aqui do Kubernetes que a gente nem viu e ele está fazendo aqui a instalação. Service Account, ConfigMap, Tem o Secret aí em algum lugar que a gente acabou vendo aqui, Cluster Holy. Eu tenho aqui o Cluster Holy Bind. Cara, eu tenho várias informações aqui, Cluster Holy Bind e por aí vai, certo? Esse cara aqui, ele vai fazer a instalação dos principais componentes para eu fazer o Kubernetes rodar. Fabrício, o que é tudo isso? Cara, é muita coisa, é muito objeto, são muitos conceitos, o Kubernetes é complexo, por isso que na formação DevOps Pro tem 60 horas de conteúdo de Kubernetes.

**[02:50]** Para você aprender mesmo Kubernetes, todos os componentes, formação DevOps Pro. Mas isso aqui já vai ajudar a gente a rodar o Prometheus aqui no nosso cluster Kubernetes. Então eu vou vir aqui e vou executar. Vou dar um clear aqui. kubectl get all. Eu tenho aqui o meu Prometheus rodando, certo? E aí ele já inclusive forneceu aqui os endereços IPs do Grafana e também do Prometheus Server. Eu vou pegar aqui o endereço IP do Prometheus Server, tá? E vou colocar aqui pra gente acessar, pegar aqui. E aí, vamos lá? Beleza? Esse aqui é o painel do Prometeus. Esse carinha aqui é o painel do meu Prometeus. Aqui, se você olhar, eu tenho a tela de consulta para poder colocar os meus comandos de consulta.

**[03:51]** E aqui, se você olhar em Target Health, eu tenho todos os endpoints, todas as informações que o Prometheus está coletando, todos os componentes. O Barnett nodes, eu tenho aqui os nodes C-Advisor, que está relacionado ao container, eu tenho aqui os pods e por aí vai, certo? Os endpoints e por aí vai. Se você olhar aqui em pods, Cara, ele está monitorando dois pods. E aí, esses pods que ele está coletando, é de um tal de Sillium. Não é da minha aplicação. O Sillium, ele é um processo, uma ferramenta de rede de container. Ele trabalha com o gerenciamento de rede de containers para o Kubernetes. É um assunto mais complexo. É realmente um assunto mais complexo.

**[04:37]** Então, não vou abordar aqui. Mas, basicamente, ele faz o gerenciamento de rede dos containers no cluster Kubernetes, certo? Então, aqui ele, por padrão, já está pegando. Mas a minha aplicação não. Pô, Fabrício, por que que ele não está pegando o da aplicação? Porque eu tenho que especificar para o Prometheus que ele vai pegar as métricas da minha aplicação ou das minhas aplicações. Como é que eu faço isso? Eu preciso colocar isso no manifesto do Kubernetes. Então se eu vir aqui no meu manifesto da aplicação, eu vou fazer o seguinte, no meu pod eu tenho aqui esse metadata que tem as labels do meu pod, certo? Eu tenho aqui as labels.

**[05:23]** Junto com as labels eu tenho um outro cara chamado de annotations. Inclusive ele já completou aqui, mas vamos tirar aqui por enquanto. As annotations também são elementos de chave valor que normalmente eu coloco para definir algumas configurações do meu objeto. Então aqui no caso eu vou configurar Para que o Prometheus colete as informações. Meus worker nodes também vão ter annotations. Diversos objetos do Kubernetes vão ter annotations. Aqui, para que o Prometheus colete as genéticas da minha aplicação, eu preciso definir algumas annotations. São duas basicamente. Tem uma terceira aqui que é opcional, mas duas aqui já vão atender. Que é o prometheus.io barra scrap igual a true, verdadeiro, colocando aqui o verdadeiro.

**[06:17]** E eu tenho aqui o prometheus.io barra port que é a porta que o meu pod está utilizando e vai expor ali a métrica para ser coletada. Certo? Então esse cara aqui configurado ele já vai fazer aqui a coleta das minhas métricas. Beleza? Pô Fabio, será que vai funcionar? Vamos ver. Eu vou fazer isso aqui junto com você. Mas antes eu quero mostrar aqui um outro que também é legal você saber, que é o prometheus.io. Barra Path, e aí esse Barra Path aqui, deixa eu consertar, esse Barra Path aqui ele vai definir o Endpoint que vai estar disponível ali a métrica. Por que eu falei que é opcional? Porque por padrão ele já usa o Barra Matrix. Se eu na minha aplicação eu mudar, aí eu vou mudar aqui. Se for, sei lá, um Barra Prom, Prometheus, sei lá, eu vou ter que mudar aqui.

**[07:17]** No meu caso, é a mesma coisa mesmo. Então, eu vou subir esse cara. Subindo esse cara, o que vai acontecer? A pipeline vai atualizar isso lá para mim. Vai levar alguns minutinhos, ele vai atualizar e o Prometheus vai começar a coletar. Então, vamos fazer isso. Percebem como as coisas se integram? Percebem como as coisas se integram? Eu vou mudar a configuração da minha aplicação, eu não vou executar a playa, eu não vou me preocupar com isso. É commit, brother. E, cara, Deus no comando, GitHub no poder. Então, vamos lá. eu venho aqui, vou botar aqui e vou definir configuração do Prometheus, certo? Comite, vamos lá, não tem Kubectl Aleluia aqui galera, vocês precisam entender cada uma dessas etapas, ok? Então executo e a gente vai ver esse cara funcionando, ok?

**[08:16]** Vamos lá. Deixa eu pegar aqui. E aí a gente vai ver esse carinha rodando. Vamos lá. Vamos ver aqui a minha action. Olha lá. Aqui. Inclusive o Prometheus está aqui aguardando. Deixa eu até cancelar esse cara. Porque quando eu subi o YAML do Prometheus... Fabrício, tem como botar ali o comportamento? Verificar só algumas pastas? Tem, mas eu não vou abordar aqui. Então vamos lá. Ele vai executar aqui. Certo? Legal. Então... Aqui eu tenho a minha aplicação rodando, certo? Eu tenho aqui a minha métrica que agora vai estar disponível. Eu vou aprovar isso aqui em produção, beleza? Dou um approve e aí show de bola. Ok. E aí ele vai rodar aqui. Cd homologação, cd produção. E aí ele vai terminar aqui produção e a gente vai ver. Se você reparar, eu já vou até atualizar aqui. Se você reparar aqui no Prometheus, Ele vai, cadê? Se a gente olhar aqui em pods, cadê? Pods. Aqui, eu já tenho ele coletando as métricas do encontro tech. Então aqui, app encontros tech, namespace tech homologue. Então aqui, homologação ele já está pegando, produção também. Então ele já aplicou essas alterações. Como eu tenho duas réplicas de cada aplicação rodando, de cada ambiente rodando, ele vai coletar das duas e de ambientes separados. Ele mostra a aplicação em Contrustech no ambiente de produção, no ambiente de homologação. Então eu consigo, com o Prometheus, rodar tanto ambiente de produção e também ambiente de homologação.

---

← [Dia 02 - Introdução a Observabilidade](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a20-dia-02-introducao-a-observabilidade.md) · [Dia 02 - PromQL](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a22-dia-02-promql.md) →
