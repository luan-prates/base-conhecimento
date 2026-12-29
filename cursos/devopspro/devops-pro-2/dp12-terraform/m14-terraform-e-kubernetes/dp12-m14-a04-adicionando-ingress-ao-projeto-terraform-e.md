---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform e Kubernetes"
aula: 4
titulo: "Adicionando Ingress ao projeto Terraform e Kubernetes"
duracao: "06:59"
status: transcrita
conteudo_id: 307
video_id: "1dea7380-9a5e-4118-8c09-1f9770c42ea7"
temas: []
---

# Adicionando Ingress ao projeto Terraform e Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform e Kubernetes](dp12-m14-terraform-e-kubernetes.md)

← [Helm Provider](../m14-terraform-e-kubernetes/dp12-m14-a03-helm-provider.md) · [Pesquisa de Satisfação](../m15-pesquisa-de-satisfacao/dp12-m15-a01-pesquisa-de-satisfacao.md) →

## Transcrição

**[00:00]** Agora vamos fazer o seguinte, para a gente encerrar aqui essa parte de providers com Kubernetes e Helm, vamos botar a aplicação para rodar legal, rodar de boa, utilizando aqui o Ingress Controller. Então eu vou pegar aqui o projeto Kubernetes, o projeto utilizando o provider do Kubernetes, o projeto utilizando o provider do Kubernetes, eu vou mudar aqui para cluster IP e nós vamos utilizar as boas práticas. Nós vamos utilizar aqui um ingress para conectar aqui ao serviço, o web page, utilizando o domínio, utilizando o ingress control. Já que está aqui, já que a gente está com esse cara aqui, vamos fazer da maneira correta. Então, agora eu vou voltar aqui na documentação.

**[00:54]** Vou voltar lá no Kubernetes e vou pegar lá o meu ingress control. Ou melhor, o meu ingress. Então, eu vou pegar o meu ingress control ou melhor o meu ingress então vou pegar aqui network v1 ingress v1 e eu vou pegar essa especificação aqui inteira pegar essa especificação aqui inteirinha só para utilizar como base não vou utilizar todo ele né aqui no caso vai ser web underscore page underscore ing service vai ser aqui o service name no caso aqui eu não vou utilizar default backend vou definir aqui só arroga aqui também não vai ter tls eu vou especificar aqui também não vai ter tls, eu vou especificar aqui também o meu ingress class name e aí eu vou botar o nginx lembrando que eu vou praticamente pegar ali o que vai ser criado como YAML e converter para o HCL.

**[02:26]** Então, aqui no caso, eu vou pegar o nome do meu service, que vai ser daqui de cima, o Bernet Service, cadê, cadê, cadê? O service name vai ser aqui, ó. Kuberneteservice.webpageservice.metadata.zero.name. Beleza. Aqui a porta vai ser a porta 80. O path aqui, no caso, eu já tenho aqui. deixa eu botar aqui http, path, backend, deixa vou botar aqui o prefix certo aqui esse carinha deixa eu ver aqui pra não fazer besteira esse aqui eu mato e agora aqui também no role eu preciso adicionar um host né, porque eu vou trabalhar aqui com um domínio, e pra facilitar aqui a host, porque eu vou trabalhar aqui com um domínio.

**[03:48]** E para facilitar aqui a minha vida, eu vou utilizar o nip.io, que é aquele serviço que gera um domínio para mim, baseado no IP que eu estou trabalhando. Então, aqui, eu vou pegar esse IP aqui. E vou colocar aqui dessa forma. Vou botarar aqui web.meuip.nip.io se você não tá entendendo aqui essa parte de ingress, de ingress control cara, vai lá no módulo de de Kubernetes, assiste as aulas para você entender e aí você volta para assistir essa aula, certo? Isso aqui é muito importante também. Bom, vamos lá, ok, e agora vamos botar esse carinha para rodar. Vamos voltar aqui. CD. Terraform. Terraform não.

**[04:45]** Kubernetes. Beleza. Terraform. Apply. Será que vai? De cara sim? Ó. Aparentemente foi. Vou adicionar aqui um recurso. Um para mudar. Que eu estou mudando aqui o tipo de service. E é assim. Be e as beleza show de bola e agora vem aqui web.com.br ponto aí vamos ver se foi olha lá funcionou E esse carinha aqui não está mais funcionando Porque eu matei lá o IP externo Mas aqui, ó Agora está funcionando Com o domínio Se eu pegar agora aqui, ó Kubectl, get all Vamos ver, ó Eu tenho aqui os meus pods Meu service virou cluster IP.

**[05:47]** E se eu executar aqui o kubectl get ingress, tem lá o meu ingress também. E se eu executar kubectl get all-n nginx ingress, eu tenho aqui também os elementos do engine next ingress controller que a gente instalou aqui utilizando o helm opa a gente utilizou aqui o certo? Então é assim que você trabalha com o Kubernetes, com o Helm, utilizando Terraform, utilizando os providers do Terraform. Lembrando o seguinte, o provider do Helm, cara, recomendo muito que você use em conjunto com a criação do seu cluster Kubernetes para instalar os seus elementos de infraestrutura, ou no Kubernetes já não acho que faça tanto sentido, porque você vai pegar ali o IAM, o padrão de mercado, e converter para HCL, que para o Kubernetes, para fazer deploy no Kubernetes e gerenciar aplicações no Kubernetes, não é tão utilizado.

---

← [Helm Provider](../m14-terraform-e-kubernetes/dp12-m14-a03-helm-provider.md) · [Pesquisa de Satisfação](../m15-pesquisa-de-satisfacao/dp12-m15-a01-pesquisa-de-satisfacao.md) →
