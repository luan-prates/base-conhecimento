---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo alguns padrões"
aula: 3
titulo: "Adapter"
duracao: "01:19"
status: transcrita
conteudo_id: 183
video_id: "d2d20c77-572d-4872-b94a-21cc90fd4a3f"
temas: []
---

# Adapter

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo alguns padrões](dp15-m24-entendendo-alguns-padroes.md)

← [SideCar](../m24-entendendo-alguns-padroes/dp15-m24-a02-sidecar.md) · [Ambassador](../m24-entendendo-alguns-padroes/dp15-m24-a04-ambassador.md) →

## Transcrição

**[00:00]** Um padrão muito utilizado na programação orientada a objetos e também em adaptações de Sidecar é o Adapter. O Adapter consiste em criar elementos que convertem uma estrutura para outra, para garantir compatibilidade entre diversos recursos. Por exemplo, digamos que eu tenho um conjunto de dispositivos IoT que envia dados de temperatura para um software local e depois envia esses dados para um serviço de nuvem que processa alertas de temperatura. Esse serviço recebe os dados em Fahrenheit, mas alguns dos meus dispositivos trabalham com Celsius. E aí, o que eu faço? Caso assim, eu posso criar um container auxiliar que verifica se a temperatura está em Celsius e converte para Fahrenheit, antes de enviar para o software de envio.

**[00:52]** Assim, eu garanto a mesma estrutura de envio dos dados, sem ter que pensar em reescrever o software principal de envio. Então, se você pensa em implementar alguma conversão de dado ou mesmo adaptar estruturas diversas para um modelo unificado, antes de você pensar em alterar o seu software, avalia se um container adapter na sua solução resolve esse problema.

---

← [SideCar](../m24-entendendo-alguns-padroes/dp15-m24-a02-sidecar.md) · [Ambassador](../m24-entendendo-alguns-padroes/dp15-m24-a04-ambassador.md) →
