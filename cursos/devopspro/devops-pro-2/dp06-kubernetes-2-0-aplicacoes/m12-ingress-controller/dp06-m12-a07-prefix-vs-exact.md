---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ingress Controller"
aula: 7
titulo: "Prefix vs Exact"
duracao: "03:12"
status: transcrita
conteudo_id: 791
video_id: "e0eec102-02dd-45b5-83b1-0928a5b74700"
temas: []
---

# Prefix vs Exact

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ingress Controller](dp06-m12-ingress-controller.md)

← [Ingress baseado em path](../m12-ingress-controller/dp06-m12-a06-ingress-baseado-em-path.md) · [Default Backend](../m12-ingress-controller/dp06-m12-a08-default-backend.md) →

## Conteúdo

Link para a documentação:
 https://kubernetes.io/docs/concepts/services-networking/ingress/#examples

## Transcrição

**[00:00]** Bom, mas antes da gente falar mais sobre domínio, entender como é que a gente faz o redirecionamento baseado em domínio com o Ingress Controller, eu quero falar com você sobre aqui mais a configuração do path. Porque aqui nas configurações de path do meu Ingress, baseado aqui no path blue e no path green, eu coloquei aqui o path type prefix e falei para você, cara, bota prefix que a gente depois vai falar um pouquinho mais sobre isso. O path type, ele significa como eu vou interpretar essas regras aqui baseadas em path. Quando eu trabalho com prefix, qualquer coisa que venha depois aqui desse path, eu vou considerar a regra desse path aqui. desse path, eu vou considerar a regra desse path aqui. Por exemplo, se eu colocar aqui, deixa eu vir aqui, se eu colocar aqui, por exemplo, barra green, barra, sei lá, barra test, barra XPTO. Se eu colocar aqui, baseado no path type prefix, os ingress, as regras que vão ser analisadas aqui de ingress, vão interpretar que essa regra aqui vai bater e eu vou bater aqui no web green.

**[01:14]** Eu vou considerar essa regra aqui de path. Caso o meu path type seja exact, dessa forma aqui, ele já não considera, caso eu coloque aqui, deixa eu botar aqui o comentário barra green barra xpto certo porque tem que bater aqui o pep exatamente como é descrito aqui na regra de inglês então quando está exército ele só vai bater aqui caso seja dessa forma aqui certo pra poder fazer o redirecionamento aqui na documentação do kubernetes eu tenho exatamente aqui explicando o tipo de path, o path type e aqui alguns exemplos se ele bate ou não. Então aqui, por exemplo, prefix quando eu boto o path raiz, ele considera qualquer path, então ele vai bater. Aqui no exact, só se eu botar o full. Aí, por exemplo, se eu colocar aqui, exact full e botar aqui o request como barra, full, barra, ele já não considera. Ele vai bater aqui como no. Aqui, um exemplora, ele já não considera ele vai bater aqui como no aqui, um exemplo melhor aqui, ele bate, quando eu boto aqui o a, a, b, b, b, ele não considera porque, putz, beleza é porque eu coloquei aqui o b, b e aqui está b, b, b, não vai bater mas, quando eu coloco aqui o b, b, b, barra, ele já considera aqui no exactra, ele já considera.

**[02:48]** Aqui no exec não, ele já não considera, entendeu? Então é importante você levar em consideração quando você coloca aqui o exec e o prefixo. Normalmente eu trabalho só com o prefixo, tá? É difícil eu utilizar aqui o exec. Eu vou confessar isso pra você de qualquer forma é esse link vai estar em baixo na documentação pra você dá uma olhada beleza

---

← [Ingress baseado em path](../m12-ingress-controller/dp06-m12-a06-ingress-baseado-em-path.md) · [Default Backend](../m12-ingress-controller/dp06-m12-a08-default-backend.md) →
