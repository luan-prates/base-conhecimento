---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Observabilidade"
aula: 7
titulo: "Como Habilitar Métricas em Aplicações"
duracao: "03:26"
status: transcrita
conteudo_id: 1408
video_id: "e59a9e82-82d6-4929-82c6-2d98b6c6a534"
temas: []
---

# Como Habilitar Métricas em Aplicações

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Observabilidade](dp22-m03-observabilidade.md)

← [Como Habilitar Métricas](../m03-observabilidade/dp22-m03-a06-como-habilitar-metricas.md) · [Principais Métricas do Istio](../m03-observabilidade/dp22-m03-a08-principais-metricas-do-istio.md) →

## Transcrição

**[00:00]** Vamos ver agora as métricas da nossa aplicação. Eu já consegui habilitar aqui as métricas do Surface Mesh. Vamos dar uma conferida aqui. Então, eu vou subir aqui, vou pegar a minha colinha aqui na própria apresentação, vou pegar o Request Result Total e vamos ver o que vai acontecer. Executo e olha lá, ele já pegou. Por que isso acontece? Porque quando eu fiz a configuração aqui do Istio e adicionei aqui o Prometheus como um Provider eu deixei aqui a opção Enable Prometheus Merge e aí a nossa métrica da aplicação ela vai ser coletada pelo Sidecar pelo Envoy e vai ser disponibilizada pelo Prometheus então ele faz isso automaticamente Ah, Fabrício, então é só fazer isso e está tudo certo? Sim e não. É importante você entender qual é a outra possibilidade que você tem. Como eu disse aqui antes, eu tenho duas formas de fazer essa coleta de métricas da aplicação. Eu posso fazer a coleta mergeada, que vai utilizar a porta 15020 do Envoy, que vai estar lá no nosso pod.

**[01:18]** e eu tenho também a coleta de métricas independente da aplicação onde eu vou precisar configurar o Prometheus para fazer a coleta da aplicação e também fazer a coleta do isho que no caso a porta vai ser diferente vai ser aqui a 15 0 90 barra estética certo então você tem essas duas formas de fazer a configuração agora um ponto muito importante a Annotation para a coleta das métricas da sua aplicação ela precisa tá adicionada lá no manifesto então aqui no caso ó vindo aqui na nossa aplicação se você olhar aqui no manifesto eu tenho aqui ó a configuração sendo feita então independente de como você vai coletar isso aqui precisa tá habilitado isso precisa tá existindo ok mas isso tudo toda essa configuração tem lá no módulo de Prometheus então não vou entrar aqui a fundo O importante é que você saiba que existem essas duas abordagens. O que eu recomendo que você faça? Eu recomendo a coleta mergeada, porque você simplifica a configuração da sua aplicação, a configuração do seu Service Mesh.

**[02:42]** É claro que cada escolha tem uma perda. Se tiver algum problema aqui no Istio, você não vai coletar as métricas da aplicação também, porque elas estão ali em conjunto, elas estão sendo feitas ali de um único endpoint. Mas, cara, vai por mim. Se o ishu tiver algum problema, estiver indisponível, você vai ter outros problemas para se preocupar. Então, normalmente, eu aplico aqui essa segunda abordagem, ok? Bom, beleza. Então, agora que você já sabe como habilitar as métricas, vamos entender um pouquinho o tipo de métrica que o ishu vai disponibilizar do nosso Service Mesh. Vamos ver aí no próximo vídeo.

---

← [Como Habilitar Métricas](../m03-observabilidade/dp22-m03-a06-como-habilitar-metricas.md) · [Principais Métricas do Istio](../m03-observabilidade/dp22-m03-a08-principais-metricas-do-istio.md) →
