---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Kind, Rate limiting e Hands-on"
aula: 11
titulo: "Complementação de Cache"
duracao: "03:57"
status: transcrita
conteudo_id: 16266
video_id: "a4fb78b0-f2f1-47a1-9acc-24c1587674f3"
temas: []
---

# Complementação de Cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Kind, Rate limiting e Hands-on](f408-m05-kind-rate-limiting-e-hands-on.md)

← [Proxy Cache](../m05-kind-rate-limiting-e-hands-on/f408-m05-a10-proxy-cache.md) · [Cache condicional](../m05-kind-rate-limiting-e-hands-on/f408-m05-a12-cache-condicional.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Seja bem-vindo a mais uma aula. Fazer uma gravação aqui rápida, uma aula complementar a nossa última aula. Falando ali um pouco dos tipos de cache. Basicamente, existem dois tipos, o que a gente chama de cache hierárquico e o cache de borda, o edge cache, eu vou fugindo um pouquinho ali, o cache hierárquico e o edge, basicamente eles vão ser estratégias um pouco mais avançadas, onde a gente consegue distribuir o nosso cache em múltiplas camadas. Então, como a gente comentou, vai melhorar tanto é a performance quanto reduzir latência ali para os usuários quando a gente fala ali do que é cheirar eu é ele ele basicamente é uma arquitetura né onde que a gente consegue estar dividindo em praticamente três camadas né ele um ali dois e ele três aí um seria quando a gente coloca um pouco mais próximo do nosso usuário.

**[01:08]** Então, por exemplo, seria a gente colocar um cache dentro do client, lá do mobile, do nosso front web. Então, você tem um cache mais próximo do cliente. Isso evitaria de estar fazendo requisições. Então, já teria ali informação que normalmente vai ser mais estática Então por exemplo pode ser um Parâmetro de configuração Prefixão ali do Do usuário A camada intermediária Costuma ser mais ou menos o gateway Então a gente consegue também estar fazendo o cache no gateway O exemplo que a gente vê no Kong Mas A Amazon IPA Gateway também tem, e na L3 ficaria ali a camada mais para o back-end, então você teria o cache de outros serviços que você consome, de um banco de dados, de um arquivo e por assim por diante.

**[02:03]** e por assim por diante. Então, quando a gente fala desse hierárquico, é quando a gente começa a distribuir o nosso cache dentro da nossa plataforma. E aí é óbvio que a gente tem que ter aquele cuidado de conseguir estar fazendo as invalidações no tempo adequado para que o cliente não esteja vendo ali as informações muito tempo desatualizada. E eu também trouxe esse desenho aqui, eu achei bem bacana que quando a gente fala do do caching de borda né, então um sistema de cache de borda, um edge cache, os dados eles são armazenados em servidores de bordas onde que a gente fala que eles estão geograficamente mais próximos dos usuários finais.

**[02:50]** Então, aqui no exemplo, você vai ter um servidor de cache no Edge aqui em Londres e outro em Miami. Então, você tem essa distribuição geograficamente. Então, isso ajuda a reduzir latência, o tempo de espera ali vai ser bem menor, melhora a experiência, entregando ali o conteúdo cada vez mais rápido pro cliente. A sobrecarga nos servidores centrais, onde precisam estar se comunicando ali, vai diminuir bastante e vai diminuir a escalabilidade. Então, um exemplo prático seria o site que utilizam o CDN, o Contra Delivery Network.

**[03:37]** Eles normalmente vão armazenar imagens, vídeos, arquivos estáticos e eles disponibilizam essas informações via cache para esses servidores de borda. Show de bola? Então é isso, espero que você tenha gostado dessa aula, um forte abraço e até a próxima!

---

← [Proxy Cache](../m05-kind-rate-limiting-e-hands-on/f408-m05-a10-proxy-cache.md) · [Cache condicional](../m05-kind-rate-limiting-e-hands-on/f408-m05-a12-cache-condicional.md) →
