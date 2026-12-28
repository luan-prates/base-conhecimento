---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 1
titulo: "Falando sobre gerenciamento de tráfego"
duracao: "02:03"
status: transcrita
conteudo_id: 7057
video_id: "89d8a951-27aa-4056-88cc-7e0f01159197"
temas: []
---

# Falando sobre gerenciamento de tráfego

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Configurando addons](../m03-instalacao/f306-m03-a07-configurando-addons.md) · [Conceitos básicos](../m04-gerenciamento-de-trafego/f306-m04-a02-conceitos-basicos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora estamos iniciando um novo capítulo aqui nesse nosso módulo de início. Nesse capítulo a gente vai falar sobre um assunto que o Istio trata com super maestria, que é a parte de gerenciamento de tráfego. Quando a gente está trabalhando com o Kubernetes, de forma geral, a gente tem basicamente, quando a gente bate num serviço, esse serviço tem os pods que estão conectados com esse serviço e o Istio faz o balanceamento de carga para esses pods. Porém, o que acontece? Quando nós estamos trabalhando com Istio, a gente tem o Sidecar Proxy, ou seja, todas as comunicações são realizadas através desse proxy. O mais legal de tudo é que o Istio Control Plane ele gerencia e configura todos esses proxies para que a gente consiga mudar o comportamento de como que as coisas vão acontecer no nosso cluster Kubernetes. Então, nesse capítulo, o que você pode esperar?

**[01:09]** Você pode esperar como a gente vai fazer essas mudanças de comportamento e os principais funcionalidades que o Istio nos traz out-of-the-box, ou seja, engavetado para a gente, pronto para uso, para que você consiga realmente tirar o máximo do seu Kubernetes e, ao mesmo tempo, conseguir trazer mais valor para a sua aplicação, inclusive trazendo outras opções de entrega e de deploy para a sua aplicação. Então, no próximo vídeo, a gente vai iniciar todo esse nosso contorno em volta do gerenciamento de tráfego para que a gente consiga trabalhar com Istio e soltar diversas funcionalidades que você vai gostar.

**[01:58]** Então, vamos lá começar a falar sobre gerenciamento de tráfego.

---

← [Configurando addons](../m03-instalacao/f306-m03-a07-configurando-addons.md) · [Conceitos básicos](../m04-gerenciamento-de-trafego/f306-m04-a02-conceitos-basicos.md) →
