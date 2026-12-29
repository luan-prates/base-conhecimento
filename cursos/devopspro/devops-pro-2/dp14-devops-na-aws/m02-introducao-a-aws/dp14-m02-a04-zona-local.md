---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Introdução a AWS"
aula: 4
titulo: "Zona Local"
duracao: "02:26"
status: transcrita
conteudo_id: 371
video_id: "50d00823-ac9a-4d90-b428-89fb510bb536"
temas: []
---

# Zona Local

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Introdução a AWS](dp14-m02-introducao-a-aws.md)

← [Zona de Disponibilidade](../m02-introducao-a-aws/dp14-m02-a03-zona-de-disponibilidade.md) · [Wavelength](../m02-introducao-a-aws/dp14-m02-a05-wavelength.md) →

## Transcrição

**[00:00]** Bom, como eu disse, cada zona de disponibilidade tem uma distância de 100 km entre elas. Mas quando eu estou falando de aplicações que precisam ter um tempo de resposta muito pequeno, principalmente quando a gente fala em jogos, aplicações móveis, quando eu tenho ali aplicações que precisam ter um tempo de resposta muito baixo, essa distância de 100 km pode atrapalhar nisso, porque eu vou acabar tendo ali uma latência muito alta. E aí que entra o conceito de zona local. A zona local é um local menor, certo? Não chega a ser um data center completo, mas é um local mais próximo do usuário e da zona de disponibilidade onde eu consigo colocar alguns serviços da AWS para diminuir justamente esse tempo de resposta, para diminuir essa latência e ter muito mais performance, mais experiência para o meu usuário. Então, se eu preciso ter aplicações com um tempo de resposta maior e que a zona de disponibilidade não me dá isso, faz sentido você colocar parte da sua solução em uma zona local.

**[01:16]** E, novamente, lá no site eu tenho aqui onde eu posso ter, onde eu tenho aqui as zonas locais. Aqui no caso, Canadá, não tem zona local. O norte da Virgínia tem aqui 12 zonas locais. Brasil, aqui no caso, não tem. Esse conceito de zona local, você só vai ter disponível em alguns lugares da AWS, em algumas regiões da AWS. Então, vale a pena você, antes de pensar em utilizar uma zona local, verificar se a região que você quer trabalhar possui essa zona local, possui zona local disponível. E também é importante você ver quais os serviços que você tem disponível na zona local, porque como eu disse, recursos que você tem disponível na zona local que como eu disse não são todos ok bom beleza eu tenho então conceito de zona de disponibilidade tem um conceito de região e tem o conceito de zona local mas entra agora um outro conceito também quando a gente quer trabalhar principalmente com partes móveis com o melhor com aplicações móveis que é o conceito de o enviando o evelin

---

← [Zona de Disponibilidade](../m02-introducao-a-aws/dp14-m02-a03-zona-de-disponibilidade.md) · [Wavelength](../m02-introducao-a-aws/dp14-m02-a05-wavelength.md) →
