---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller (Nova versão"
aula: 9
titulo: "Definição do DNS"
duracao: "06:11"
status: transcrita
conteudo_id: 169
video_id: "1653bb9b-04a2-4b11-8e18-65ac8d34f354"
temas: []
---

# Definição do DNS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller (Nova versão](dp15-m22-expondo-a-sua-aplicacao-com-ingress.md)

← [Instalação do Ingress Controller na Digital Ocean](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a08-instalacao-do-ingress-controller-na-digital-ocean.md) · [Alteração no manifesto do Ingress](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a10-alteracao-no-manifesto-do-ingress.md) →

## Transcrição

**[00:00]** Agora vamos dar uma olhada aqui, kubectl get-service-n ingress-enginex, que aí é justamente o namespace do ingress-controller. Agora sim, está aqui o IP externo que ele criou para o meu ingress-controller. que ele criou para o meu ingress controller se eu vir aqui e colocar o ip a lá ele já tá batendo no nginx ingress controller então beleza a instalação tá feita com sucesso eu tenho aí o meu cluster kubernetes na digitalocean com o nginx ingress controller mas agora eu quero trabalhar com o domínio, né? Eu quero ser capaz de digitar ali um endereço e conseguir apontar para o Nginx Ingress Controller e ele ler as regras de rotas baseadas nos Ingress e redirecionar lá para os SERSs e para os pods que eu defini, certo?

**[01:02]** Para isso, eu vou trabalhar com o domínio que eu tenho aqui, no caso, não vou utilizar o nip.io porque eu quero um cenário próximo ao de produção. Eu recomendo fortemente que você adquira aí um domínio, pode colocar o seu nome, .com.br, .net, enfim, adquire um domínio, é bastante importante para você treinar essa parte de redirecionamento de rota, host, domínio, é, vale a pena. E para isso, eu vou utilizar aqui o serviço da GoDaddy, que eu, Fabrício, utilizo o serviço da GoDaddy para adquirir os meus domínios. da Goldelli para adquirir os meus domínios. Aqui tem alguns domínios que fazem parte aqui, que pertencem a mim e eu vou utilizar aqui o domínio da iniciativa Kubernetes, que é um domínio que eu não estou utilizando, eu não estou mais fazendo o evento iniciativa Kubernetes, então eu vou utilizar esse cara.

**[01:59]** Deixa eu ver aqui, aqui em domínios, certo? Vamos lá, vamos ver o que ele vai mostrar aqui. Agora sim. Deixa eu ver aqui, ó, iniciativa Kubernetes. Beleza, abro aqui. Aí agora sim, ó, gerenciar DNS. Beleza. Aí aqui eu tenho todas as configurações, né, do meu domínio, os apontamentos dele. Inclusive está aqui o último apontamento que eu utilizei, o último servidor que eu apontei para ele. Eu apontei ele, na verdade. E agora eu vou alterar isso. Repara que eu tenho aqui alguns tipos de registros aqui no meu DNS. Mas vamos focar aqui em dois. Ou melhor, aqui no meu DNS mas vamos focar aqui em dois ou melhor aqui no caso só tem dois mas eu vou explicar aqui um terceiro o tipo A e o tipo CNAME tem também o tipo AAAA certo o tipo A ele aponta o domínio para um endereço IP certo então sempre que eu vou trabalhar apontando para o endereço IP eu vou utilizar o tipo A o tipo A A A A são quatro A's ele aponta para o IP também só que o IP do tipo 6 versão 6 beleza e o CNAME ele aponta para um domínio específico. Você vê que, por exemplo, eu tenho um CNAME www, que é o www.iniciativacobernet.com.br e ele redireciona lá para a iniciativa cobernet.com.br.

**[03:32]** Beleza? Então, o CNAME é sempre quando eu for trabalhar ali com subdomínios, ou quiser redirecionar um domínio para o outro, eu vou utilizar o CNAME. No caso aqui, eu vou ter o subdomínio blue e o green, então tem que adicionar aqui o tipo CNAME apontando aqui para o blue e o valor aqui no caso eu vou colocar arroba, que aí eu vou direcionar para o iniciativa kubernetes.com.br, vou botar para o domínio raiz. vou botar o dominio raiz o ttr que eu vou colocar deixar que uma hora mesmo o time to live vou adicionar aqui beleza atual vou adicionar aqui mais um vai ser o CNAME eu vou botar aqui o green eu vou apontar também aqui para o arroba vou botar uma hora também e vou adicionar aqui o registro beleza vou adicionar aqui parabéns adicionou aqui mais um registro e tal. Agora eu vou fazer o seguinte, eu vou mudar aqui o IP do meu raiz aqui, do meu iniciativa kubernetes.com.br.

**[04:53]** Eu vou pegar o IP aqui no meu external IP. Vou editar aqui. Beleza, salvo. Quem vai atualizar? Ok, atualizou aqui, beleza, salvo, pinguem atualizar, ok, atualizou aqui, beleza, e agora, o que que eu vou fazer? Eu vou testar esse cara, eu vou dar um ping aqui, iniciativa, ubernets.com.br, vamos dar uma olhada, olha lá, ele já está batendo no IP, então se eu vir aqui, deixa eu cancelar aqui, se euar duas vezes muito bem eu vou colocar aqui blue.iniciativacobernet.com.br e aqui eu vou colocar também o green.iniciativacobernet.com.br beleza todos eles estão apontando para o meu nginx ingress controller agora que que eu vou fazer eu vou alterar o meu ingress primeiro vou adicionar a aplicação e alterar o ingress no próximo vídeo

---

← [Instalação do Ingress Controller na Digital Ocean](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a08-instalacao-do-ingress-controller-na-digital-ocean.md) · [Alteração no manifesto do Ingress](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a10-alteracao-no-manifesto-do-ingress.md) →
