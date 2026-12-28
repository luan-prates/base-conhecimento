---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Balanceamento de carga"
aula: 1
titulo: "Introdução ao balanceamento de carga"
duracao: "02:45"
status: transcrita
conteudo_id: 16236
video_id: "ee5ce182-ea03-4dd9-b139-8001bbb96df3"
temas: []
---

# Introdução ao balanceamento de carga

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Balanceamento de carga](f408-m03-balanceamento-de-carga.md)

← [Kong + Prometheus](../m02-kong/f408-m02-a09-kong-prometheus.md) · [Definição de balanceamento](../m03-balanceamento-de-carga/f408-m03-a02-definicao-de-balanceamento.md) →

## Transcrição

**[00:00]** Olá, seja bem-vindo ou bem-vinda ao módulo 3. Meu nome é Wander e eu serei o instrutor que irá passar o conteúdo sobre o balançamento de carga e rotinhamento. Antes de seguirmos para o conteúdo, eu gostaria de passar uma visão geral da estrutura desse módulo, onde iremos conversar sobre definição de balançadores de carga, iremos conversar um pouco sobre alta disponibilidade. Embora balançadores de carga são componentes que habilitam a alta disponibilidade, esse tema é um pouco mais amplo, principalmente quando a gente está falando de grandes soluções. Iremos conversar um pouco sobre algoritmos de balanceamento de carga. Em algumas plataformas ou clouds, você não tem exatamente uma possibilidade de configurar esses algoritmos, mas dependendo do contexto, acreditamos que seja interessante você ter conhecimento de como eles se comportam e como eles são aplicados.

**[01:03]** E aí, ao final desse tópico, eu vou fazer uma pequena demonstração disso no ambiente da Amazon. Depois vamos conversar sobre os dois tipos diferentes de balançadores de carga que nós temos, que são os balançadores L4 e L7, onde também vamos falar de definição e talvez alguns padrões comuns que a gente adota em ambiente Amazon. Vamos falar então também dos balanceadores L7, onde também vamos falar de definição, padrões comuns de topologia, os diferentes tipos de modelos de roteamento que nós temos nesse tipo de balanceador. Vamos conversar sobre Stick Sessions.

**[01:50]** Stick Sessions é importante, principalmente quando a gente está falando de empresas que ainda estão fazendo um movimento de aplicações legadas para o ambiente cloud e para algumas soluções modernas que acabam utilizando WebSockets também é interessante ter esse tipo de conhecimento de como isso é configurado. E por final a gente vai falar sobre Smart Routing e Policy-Based Routing, que basicamente vamos conversar aqui sobre dois tipos que é o Geolocation e Latência e eu vou fazer uma pequena demonstração desse comportamento usando o Route 53 na Amazon também bom, acho que era isso por enquanto eu vejo vocês na primeira aula

---

← [Kong + Prometheus](../m02-kong/f408-m02-a09-kong-prometheus.md) · [Definição de balanceamento](../m03-balanceamento-de-carga/f408-m03-a02-definicao-de-balanceamento.md) →
