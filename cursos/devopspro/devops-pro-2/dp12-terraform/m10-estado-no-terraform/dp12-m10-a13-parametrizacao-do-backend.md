---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 13
titulo: "Parametrização do Backend"
duracao: "05:30"
status: transcrita
conteudo_id: 289
video_id: "584e6c6e-8c87-455b-9ab0-6ebd06100c8d"
temas: []
---

# Parametrização do Backend

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Backend Remote com Kubernetes](../m10-estado-no-terraform/dp12-m10-a12-backend-remote-com-kubernetes.md) · [Introdução](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a01-introducao.md) →

## Transcrição

**[00:00]** Só que eu tenho um problema aqui. No Kubernetes, aqui no meu caso aqui, cara, eu coloquei o kubiconfig, o arquivo do kubiconfig, todo no meu código. Eu coloquei aqui direto no meu back-end. E, putz, eu não quero fazer isso. Não quero trabalhar dessa forma. Não quero colocar no código para deixar que qualquer um tenha acesso não quero parametrizar aqui dessa forma né aí você vai pensar assim a Fabrício bota uma variable aí e coloca o var que funciona né dessa forma aqui provavelmente você pensou em colocar aqui um var.suffix, e por aí vai, mas isso aqui não funciona, certo?

**[00:47]** Eu tenho que utilizar o backend config, porque eu não vou estar trabalhando aqui com variáveis, eu quero configurações do meu backend. Então, aqui, o que eu vou fazer? Eu vou tirar esse cara, certo? Isso funciona para qualquer outra parametrização dos outros backends, do PostGrid também funciona, do Azure funciona, isso aqui é para a parametrização do backend de uma forma geral. Aqui, no caso, eu vou utilizar o Kubernetes, que é o que a gente está usando nesse momento. Então, o que eu vou fazer aqui? Eu tirei esse cara daqui o back-end do kubernetes e agora eu vou passar esse cara na linha de comando eu vou utilizar aqui o terraform init vou botar aqui no caso não vou utilizar o migrate state e vou passar aqui o back-end-config, certo?

**[01:47]** E aqui eu vou passar justamente os parâmetros que ele pede. Deixa eu pegar aqui na documentação, back-end-to-fix, certo? Passar aqui, passando aqui justamente o valor que eu utilizei que foi acho que foi estado né o estado e aqui eu vou passar o outro back-end config passando aqui o caso aqui o meu config.pf o caso aqui o meu config path certo colocando aqui beleza e agora eu dou aqui o apply terraform apply e olha lá não tem alteração porque eu tô utilizando o mesmo estado né então ele identificou que eu estou utilizando os mesmos parâmetros eu só mudei de lugar tá tudo certo não tem problema nenhum eu posso fazer também o seguinte eu posso utilizar no caso do terraform se eu olhar aqui na documentação eu tenho aqui ó cadê embaixo, eu tenho as variáveis de ambiente, cadê? Deixa eu vir aqui, cadê?

**[03:31]** Aqui, ó, eu tenho aqui como passar por variáveis de ambiente, ó, user, o kubepathword, kubesecure, todos os parâmetros ele me passa aqui também por variável de ambiente. E aí no caso, o config path, eu tenho aqui o config, o kub, config path. Então eu posso vir aqui e passar via export. coloco aqui config path bota aqui o meu diretório aqui beleza e aí o init eu não preciso nem colocar ali o sufixo cadê ou melhor não preciso colocar aqui o arquivo config, executo aqui dessa forma, beleza, migrate, opa, coloco aqui init, backend config, secret suffix, beleza, deixa eu botar aqui migrate state, beleza, aí eu venho aqui o apply a mesma coisa lá ele não considera nenhuma alteração porque eu ainda estou utilizando ali o mesmo secret. Então, na documentação de cada um, você consegue ver também as variáveis de ambiente para você configurar.

**[05:12]** Certo? E aqui, você pode utilizar o backend config para também passar direto por linha de comando, sem ter que colocar no arquivo o texto e comprometer a segurança das credenciais da sua persistência.

---

← [Backend Remote com Kubernetes](../m10-estado-no-terraform/dp12-m10-a12-backend-remote-com-kubernetes.md) · [Introdução](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a01-introducao.md) →
