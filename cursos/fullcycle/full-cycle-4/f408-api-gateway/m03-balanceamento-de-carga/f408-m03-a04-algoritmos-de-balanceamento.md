---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Balanceamento de carga"
aula: 4
titulo: "Algoritmos de balanceamento"
duracao: "06:25"
status: transcrita
conteudo_id: 16239
video_id: "8dd7026d-9d11-4093-a827-1e272f2229b1"
temas: []
---

# Algoritmos de balanceamento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Balanceamento de carga](f408-m03-balanceamento-de-carga.md)

← [Alta disponibilidade](../m03-balanceamento-de-carga/f408-m03-a03-alta-disponibilidade.md) · [Criação de load balancers](../m03-balanceamento-de-carga/f408-m03-a05-criacao-de-load-balancers.md) →

## Transcrição

**[00:00]** Agora vamos conversar sobre algoritmos de balançamento de carga. Primeiramente, acho que é válido comentar aqui que, dependendo do contexto, você não vai poder customizar o algoritmo de balançamento de carga. Um exemplo disso é o caso da Amazon, que os seus balançadores de carga já possuem algoritmos pré-definidos, dependendo do contexto de configuração. Um primeiro algoritmo que a gente vai conversar aqui é o RoundingRobin. Ele é um algoritmo bem comum. Ele utiliza um sistema de distribuição de requisições de maneira sequencial entre todos os nós de servidores que ele possui, fazendo uma lista circular.

**[00:48]** A vantagem aqui é que ele é simples de implementar, ele tem uma boa distribuição em cenários homogêneos e a principal desvantagem dele aqui é que ele não considera a carga em tempo real dos servidores. O que isso quer dizer? Que se você tiver um nó de servidor que esteja com problema de degradação, ele não vai conseguir perceber isso até que o servidor fique totalmente indisponível. Um outro algoritmo que é conhecido é o List Connections. Ele é um algoritmo um pouco mais inteligente porque ele encaminha as requisições para o servidor com o menor número de conexões ativas. A vantagem dele é que ele é mais dinâmico e mais responsivo à carga atual. Ele é uma boa escolha para conexões mais persistentes, como WebSockets.

**[01:37]** E a desvantagem é que ele requer um monitoramento em tempo real, o que eu imagino que pode adicionar um pouco mais de latência, porque ele precisa ler métricas para tomar essa decisão. E pode não refletir a carga computacional real, o que isso quer dizer? Que o número de conexões não é proporcional ao consumo de recursos computacionais, que aí eu estou falando de CPU e memória. que aí eu estou falando de CPU em memória um outro algoritmo conhecido é o consistente hashing ou IP hashing basicamente ele gera um hash do IP do cliente e isso determina qual é o servidor de destino e isso faz com que aquele cliente tenha a tendência para ir sempre para o mesmo servidor as vantagens é que ele mantém uma afinidade tenha a tendência para ir sempre para o mesmo servidor.

**[02:27]** As vantagens é que ele mantém uma afinidade, é útil para cache, sessões de memória, coisas do gênero. A desvantagem é que ele pode gerar uma distribuição desigual dado o cálculo do hashing. E ele é sensível a mudanças na lista de servidores. Um outro algoritmo que também é conhecido, ele é o RobinRobin, só que com a visão de definição de peso. Então, ele tem o mesmo comportamento do RobinRobin, que a gente conversou aqui já, mas a diferença é que você pode ter ali um conjunto de servidores com tamanhos diferentes, ou seja, são servidores heterogêneos e talvez você queira fazer uma distribuição diferente do balanceamento de carga nesse contexto. Para dar um exemplo aqui em contexto de Amazon, às vezes você tem uma máquina tamanho small, uma máquina tamanho medium e uma máquina tamanho extra-large.

**[03:31]** E você quer definir que a extra-large vai ter 50% de todas as requisições, a small vai ter 20% e a medium 30%, totalizando ali 100% da distribuição. Então, falando aqui das vantagens, ela é útil para ambientes heterogêneos, fácil ajuste de distribuição e a desvantagem é que pesos estáticos não refletem a carga em tempo real. Um outro algoritmo, que inclusive esse é utilizado pelo Network Load Balancer da Amazon, ele é bem parecido com o Consistent Hashing, que a gente acabou de conversar aqui, que, diferentemente do Consistent Hasash, que a gente acabou de conversar aqui, que, diferentemente do ConsistenteHash, que usa o cálculo de hash em cima somente do IP do cliente, esse algoritmo aqui, ele usa cinco atributos para poder fazer a computação do hash, né? Então, ele usa o IP de origem, a porta de origem, IP de destino, porta de destino e o próprio protocolo.

**[04:28]** A vantagem dele é que ele é mais determinístico, ele é mais escalável, ele não tem estado. E a desvantagem são as redistribuições totais que podem acontecer no cluster. Ou no balanceamento de carga. Ele não tem afinidade por cliente. Não se adapta a carga atual dos seus alvos aqui. E também pode concentrar tráfego se muitos fluxos compartilharem a mesma tupla. Ou o mesmo hashing. Então imagine que várias conexões acabem calculando um hashing. Que direcione sempre para o mesmo servidor. Então isso pode fazer uma distribuição de conexão bem desigual. O último algoritmo que a gente vai conversar aqui é o List Outstanding Requests.

**[05:14]** Ele é um algoritmo de balançamento de carga que distribui as requisições para o servidor que tem o menor número de requisições pendentes ou em processamentos. Inclusive esse é o algidor que tem o menor número de requisições pendentes ou em processamentos. Inclusive esse algoritmo que o Application Load Balancer da Amazon utiliza, na verdade ele utiliza dois, o Robin-Robin, quando a gente está falando de instâncias que estão sendo configuradas com base em Instance IDs ou com base em IPs. E quando a gente fala de lambdas, ele aplica este aqui, que é o List Outstanding Requests. Ele tem como vantagem ser adaptativo, ele melhora o tempo de resposta médio, evita sobrecarga em servidores lentos ou com menor capacidade e a desvantagem é que ele requer estado.

**[06:03]** Ele pode gerar latência adicional, dada a ineficiência do monitoramento. Então, como ele precisa das métricas de monitoramento e ele requer saber o estado daqueles componentes cujo qual ele está fazendo a distribuição das requisições, isso pode acabar adicionando um pouco de latência.

---

← [Alta disponibilidade](../m03-balanceamento-de-carga/f408-m03-a03-alta-disponibilidade.md) · [Criação de load balancers](../m03-balanceamento-de-carga/f408-m03-a05-criacao-de-load-balancers.md) →
