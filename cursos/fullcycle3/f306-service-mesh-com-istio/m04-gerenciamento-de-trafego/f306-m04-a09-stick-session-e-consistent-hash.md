---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 9
titulo: "Stick session e consistent hash"
duracao: "02:10"
status: transcrita
conteudo_id: 7069
video_id: "0bc0b938-ae45-4d6e-a340-adca6b05094d"
temas: []
---

# Stick session e consistent hash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Tipos de load balancer](../m04-gerenciamento-de-trafego/f306-m04-a08-tipos-de-load-balancer.md) · [Dinâmica do consistent hash](../m04-gerenciamento-de-trafego/f306-m04-a10-dinamica-do-consistent-hash.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora eu quero passar aqui para você um conceito bem interessante que o Istio tem, que vai te ajudar muito a conseguir fazer testes, algumas provas de conceito, com versões diferentes que você acabou de colocar aí, por exemplo, em produção. O grande ponto é que vamos imaginar que eu tenho a versão 1 e a versão 2. Na versão 1 aparece, sei lá, o logo de uma cor amarela, por exemplo, e a versão 2 aparece o logo com a cor vermelha. O grande ponto é que, imagina que eu estou acessando a sua aplicação, aí quando eu acesso a primeira vez, eu bato na versão 1, então apareceu amarelo, mas logo em seguida, quando eu der um refresh para o próximo à tela, ele me manda para a versão 2 e aí aparece o logo azul para mim. Aí, novamente, eu acesso de novo, ele me manda para a versão 1, daí tem hora que ele manda para a versão 2 e o meu logo fica trocando de cor o tempo inteiro.

**[01:02]** Então, a grande questão aqui pra gente é o seguinte, como que eu faço para fazer com que o usuário, uma vez que ele acesse, por exemplo, a versão 1, todas as próximas vezes ele consiga sempre acessar a versão 1 e não ser mais redirecionado para a versão 2. Então, isso aí é uma questão extremamente importante, eu acredito que somente com esse exemplo simples que eu acabei de te dar, já dá pra perceber que ele é muito relevante essa questão. Muita gente conhece esse tipo de recurso como Stick Session, ou seja, é uma sessão que fica grudada, normalmente, no load balancer, para ele saber para qual lado ele vai mandar determinada requisição. O Istio tem um esquema para você fazer algo parecido com isso. O Istio não tem necessariamente uma Stick Session embutida, mas dá pra você conseguir trabalhar bem com ele. E é isso que eu vou querer te mostrar agora, no nosso próximo vídeo. Então, vamos lá!

---

← [Tipos de load balancer](../m04-gerenciamento-de-trafego/f306-m04-a08-tipos-de-load-balancer.md) · [Dinâmica do consistent hash](../m04-gerenciamento-de-trafego/f306-m04-a10-dinamica-do-consistent-hash.md) →
