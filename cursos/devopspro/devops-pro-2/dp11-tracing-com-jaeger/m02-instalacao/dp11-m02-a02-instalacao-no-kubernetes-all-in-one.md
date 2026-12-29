---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Tracing com Jaeger"
modulo: "Instalação"
aula: 2
titulo: "Instalação no Kubernetes - All in One"
duracao: "05:21"
status: transcrita
conteudo_id: 231
video_id: "5928e35e-cdf5-4e93-8cc2-a517720544e9"
temas: []
---

# Instalação no Kubernetes - All in One

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Tracing com Jaeger](../dp11-tracing-com-jaeger.md) › [Instalação](dp11-m02-instalacao.md)

← [Instalação com Docker](../m02-instalacao/dp11-m02-a01-instalacao-com-docker.md) · [Instalação no Kubernetes - Ambiente em Produção](../m02-instalacao/dp11-m02-a03-instalacao-no-kubernetes-ambiente-em-producao.md) →

## Transcrição

**[00:00]** Bom, então agora que já foi feita a instalação utilizando o DocCompose, vamos instalar no Kubernetes. No Kubernetes eu vou mostrar as duas formas, utilizando o All-in-One para ambiente de desenvolvimento, para criação de POCs, que mesmo que não seja recomendado você utilizar no Kubernetes o All-in-One, em ambiente de desenvolvimento, POCs, se você estiver utilizando o esticar fold para desenvolver os seus microserviços pode ser muito útil mas não vai colocar isso em produção em produção nós vamos fazer aqui utilizando o Helm primeiro aqui utilizando o all-in-one com manifesto em emol primeira coisa que eu vou fazer vai ser criar aqui o meu Cluster Kubernetes vou criar aqui o K3D deixa eu botar aqui na tela vou botar aqui K3D cluster create vou botar aqui em alta disponibilidade inclusive 3 Agents e 3 Servers enquanto ele está criando aqui eu vou para o meu vesti code então vem aqui vou criar aqui o meu depoimento depoimento.com e amor esse modo aqui eu vou disponibilizar para vocês aí na plataforma o e é meu pronto certo para não perder muito tempo aqui digitando já que é uma instalação simples vai ser utilizada só para desenvolvimento certo vou colocar aqui 1.28 a gente utilizou antes mas não vou focar muito nesse nesse modo aqui já que ele é só para desenvolvimento e POC mas nada diferente do que eu já fiz lá com o docker

**[01:46]** compose aqui coloquei a imagem declarar a imagem cria o deployment réplica set o número de réplicas o selector aqui labels as portas que eu vou expor e aqui o meu serviceço certo nada diferente tá aqui criando acabou agora do um cria e eu vou aplicar aqui ó cubicetl apply-f deployment aqui criei cubicetl getall ele vai começar aqui um pod, deixa eu ver aqui, kubectl get all, já está rodando, como eu estou rodando ele aqui com o K3D e eu não fiz bind de porta, nada disso, eu vou utilizar aqui o recurso, cadê aqui o meu kubectl get service? O recurso do port forward, para poder acessar.

**[02:48]** Então, kubectl port forward service, no caso aqui, IEG, vai ser a porta 16.6.8.6. 16.6.8.6. Executo, beleza. 686 16 686 Executo Beleza Vem aqui, cadê o meu Minha janela Deixa eu pegar aqui uma janela do meu browser Localhost 16 686 localhost 16.6.8.6 tá lá rodando no meu kubernetes certo novamente essa forma que você vai utilizar só em desenvolvimento utilizar para POC porque é aquela forma onde eu tenho todos os meus componentes rodando em um processo e rodando esse cara em memória tanto que você vê que eu não estou utilizando volume nada disso eu ver aqui ó deixou não refresh aqui eu já tenho um serviço pods, se eu vir aqui e deletar esse cara, kubectl delete pods, deletar esse cara cadê ele?

**[04:26]** vai lá meu amigo tá aqui, cria obctl get pods tá aqui ó, running se eu for aqui rodar, olha lá ele já nem me mostra mas se eu for aqui e rodar minha solução o ctr, get pods, tá aqui rodando, ah faltou port forward né eu não ia mostrar nem o outro mas se eu rodar aqui ó aí nem mostrou o dado aqui ainda, nem atualizou atualizou agora não find aqui ó 423 então eu perco os dados não utilize em produção vamos ver agora como fazer a instalação utilizando o realme para ir sim você utilizar em produção

---

← [Instalação com Docker](../m02-instalacao/dp11-m02-a01-instalacao-com-docker.md) · [Instalação no Kubernetes - Ambiente em Produção](../m02-instalacao/dp11-m02-a03-instalacao-no-kubernetes-ambiente-em-producao.md) →
