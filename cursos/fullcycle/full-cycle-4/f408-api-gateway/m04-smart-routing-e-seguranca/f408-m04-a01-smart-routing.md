---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 1
titulo: "Smart Routing"
duracao: "02:07"
status: transcrita
conteudo_id: 16246
video_id: "a638fd0c-1634-42c3-836c-909c3d904598"
temas: []
---

# Smart Routing

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Hands-on de tipos de balanceadores Pt.3](../m03-balanceamento-de-carga/f408-m03-a10-hands-on-de-tipos-de-balanceadores-pt-3.md) · [Demonstração Smart Routing](../m04-smart-routing-e-seguranca/f408-m04-a02-demonstracao-smart-routing.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre Smart Routing e Policy-Based Routing. Então, Smart Routing ou Policy-Based Routing, ele é uma abordagem de roteamento mais inteligente que permite a gente decidir o melhor caminho para aquele tráfego utilizando políticas específicas que não seja somente um roteamento tradicional com base em destino IP. O objetivo aqui é fazer um roteamento que possa ajudar a gente a respeitar a regulação, ou trazer uma experiência melhor para o usuário, ou restringir o acesso ao conteúdo mesmo, que é o caso que a Netflix acaba aplicando aqui, que a Netflix acaba aplicando aqui, que faz com que muitos acabem utilizando VPNs para a gente poder acessar conteúdos de outros países.

**[00:55]** E aqui a gente vai falar de dois tipos. O primeiro é o geolocation, que considera a localização geográfica do cliente. Geralmente é realizado através do endereço de IP de origem. Aqui o caso de uso é direcionar o usuário para data centers ou regiões mais próximas fisicamente, ou servir conteúdo local ou com restrições de localização. O outro caso que a gente tem é o latency-based routing. Basicamente a gente está querendo que o cliente realize o... A gente está querendo realizar o roteamento do cliente para endpoints que oferecem menor latência de rede percebida. E isso acontece com base em medições entre os resolvers DNS e os endpoints.

**[01:42]** Então, o objetivo aqui é melhorar a experiência do usuário, principalmente em aplicações globais, reduzir a latência de aplicações interativas, então isso é super útil quando a gente fala de jogos, streaming ou aplicações SaaS, e garantir que os clientes sempre acessem o servidor mais rápido, não apenas o mais próximo.

---

← [Hands-on de tipos de balanceadores Pt.3](../m03-balanceamento-de-carga/f408-m03-a10-hands-on-de-tipos-de-balanceadores-pt-3.md) · [Demonstração Smart Routing](../m04-smart-routing-e-seguranca/f408-m04-a02-demonstracao-smart-routing.md) →
