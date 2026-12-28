---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 2
titulo: "Demonstração Smart Routing"
duracao: "03:37"
status: transcrita
conteudo_id: 16247
video_id: "9867f1ac-55fc-4aaf-81c3-242421b3f815"
temas: []
---

# Demonstração Smart Routing

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Smart Routing](../m04-smart-routing-e-seguranca/f408-m04-a01-smart-routing.md) · [Deletando componentes](../m04-smart-routing-e-seguranca/f408-m04-a03-deletando-componentes.md) →

## Transcrição

**[00:00]** Bom, agora vamos fazer a nossa última demonstração. A ideia aqui é a gente fazer um pequeno laboratório utilizando esse conceito de Policy-Based Routing, ou Smart Routing. Nesse contexto aqui, a gente vai acabar utilizando o Route 53 para poder fazer essa parte de roteamento. E aqui a ideia é a gente provisionar duas infraestruturas iguais, uma em US Istuan que seria a Norte Virgínia e a outra em SA Istuan que seria São Paulo aqui é uma visão da topologia então aqui como vocês podem ver, teremos aqui duas infraestruturas uma SA IstIST1 e uma US-IST1, com duas, com dois nós de servidores em cada uma, né, o NO1 e o NO2 em máquinas EC2, com um application load balancer em cada uma, internet gateways configurados com NAT gateways para a gente conseguir proceder com as instalações, e aí a ideia é que o usuário na hora que resolver um DNS através do Route 53 o Route 53 vai retornar para ele num primeiro lab, como ele vai estar com roteamento com base em peso a ideia é que na amostragem de requisições o usuário seja balanceado igualmente entre as duas regiões.

**[01:31]** E no segundo DNS que a gente vai publicar aqui no Route 53 com a Policy Based Geolocation, ele vai tender a rotear, no meu caso, eu que estou em São Paulo, para o ambiente de São Paulo, ou melhor dizendo, para a região de São Paulo. Se você estiver em outra localidade que não seja o Brasil, provavelmente, dependendo da região que você estiver, ele vai te rotear para a região do norte da Virgínia. Então, aqui seguindo para a demonstração 3, vamos fazer dois provisionamentos. Um na Virgínia e outro em São Paulo, utilizando exatamente o mesmo script de CloudFormation, só que com duas parametrizações diferentes.

**[02:21]** Visão de availabilityações diferentes, visão de availability zones diferentes e a parametrização também de imagens, elas são diferentes, elas possuem IDs diferentes em regiões diferentes, então vou precisar provisionar com duas identificações de imagens diferentes além de especificar as zonas de disponibilidade. Então vamos fazer o primeiro provisionamento olhando para a região de West East One. Ok, está submetido à criação e eu vou fazer já para a região de São Paulo. fazer já para a região de São Paulo. Beleza, submetemos a criação. Então aqui eu estou no norte da Virgínia, CloudFormation, está provisionando aqui o S e agora eu vou pular para a região de São Paulo.

**[03:27]** E aqui ele está provisionando a região de São Paulo. Bom, eu volto assim que ele tiver concluído o provisionamento das duas regiões.

---

← [Smart Routing](../m04-smart-routing-e-seguranca/f408-m04-a01-smart-routing.md) · [Deletando componentes](../m04-smart-routing-e-seguranca/f408-m04-a03-deletando-componentes.md) →
