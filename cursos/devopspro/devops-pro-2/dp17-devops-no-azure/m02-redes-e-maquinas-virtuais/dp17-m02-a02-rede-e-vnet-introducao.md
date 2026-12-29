---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Redes e Máquinas Virtuais"
aula: 2
titulo: "Rede e VNet - Introdução"
duracao: "05:14"
status: transcrita
conteudo_id: 1114
video_id: "5545fa79-b8e9-4108-acc1-532dab22e000"
temas: []
---

# Rede e VNet - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Redes e Máquinas Virtuais](dp17-m02-redes-e-maquinas-virtuais.md)

← [Introdução](../m02-redes-e-maquinas-virtuais/dp17-m02-a01-introducao.md) · [Rede e VNet - Prática](../m02-redes-e-maquinas-virtuais/dp17-m02-a03-rede-e-vnet-pratica.md) →

## Transcrição

**[00:00]** Bom, antes da gente começar aqui a criar realmente as nossas redes, nossas subredes no Azure, vamos entender os componentes que fazem parte dessa solução e como colocar os nossos recursos na rede. Então vamos lá, eu vou compartilhar aqui a minha tela e toda vez que a gente fala em rede no Azure, a gente vai utilizar aqui a VNet. VNet nada mais é do que o serviço de rede do Azure. Então toda vez que eu for criar uma solução, definir uma arquitetura, criar um ambiente para a minha empresa, eu vou utilizar a Vnet. E aí todos os meus componentes vão estar dentro dessa Vnet. Você pode pensar numa Vnet, numa rede, como se fosse um condomínio, onde você tem ali diversas pessoas morando dentro desse condomínio. E todo condomínio, ele tem também os prédios, onde você separa ali por blocos cada um dos prédios e você vai ter as pessoas morando dentro dos seus blocos e também nos seus apartamentos.

**[01:04]** morando dentro dos seus blocos e também nos seus apartamentos. E quando a gente fala aqui em rede, quando a gente fala em Vnet, eu posso dizer que a Vnet é o meu condomínio. E o que é o meu prédio, o meu bloco com o meu prédio? Pode ser uma subnet, onde eu vou ter uma subdivisão dentro da minha rede para colocar os meus componentes. E o que você pode fazer com uma subnet? Você pode segregar os seus componentes. Por exemplo, eu posso ter aqui, ou melhor, você deve ter, na verdade, uma subnet para rodar aqui o seu banco de dados, por exemplo, o seu database, colocando aqui a sua solução de banco de dados, por exemplo, o seu database, certo? Colocando aqui a sua solução de banco de dados e você vai ter ali uma outra subnet para rodar a sua aplicação web.

**[01:56]** E aí, é claro, a aplicação web vai se comunicar aqui com esse banco de dados. Dessa forma, você consegue segregar os componentes, você consegue ter um controle, um gerenciamento muito melhor e você consegue ter elementos de segurança. Por quê? Você pode definir aqui que somente as instâncias que são de web, que são ali os meus servidores web, a minha aplicação web, pode se comunicar aqui com o banco de dados. Você pode pensar aqui que a instância em si é como se fosse o apartamento num condomínio e para garantir essa segurança, você vai ter ali o zelador, o porteiro ali daquele prédio, e aí o porteiro, ele vai ser o que a gente chama de Security Group.

**[02:51]** E um ponto aqui muito importante, principalmente quem vem do mundo AWS. Quando a gente fala em Security Group na AWS, o Security Group é vinculado à instância, à máquina virtual ou ao serviço que você está executando. E aí, quando a gente quer colocar a segurança a nível de subnet, eu quero bloquear aqui os meus acessos a nível de subnet, eu vou ter aqui o Network ACL. E aqui é diferente, no Azure você vai ter o security group atuando tanto na sua subnet quanto nas suas instâncias, então você pode vincular um security group a uma máquina virtual ou a sua subnet, certo? E um ponto muito importante aqui também, no Azure sua subnet, certo? E um ponto muito importante aqui também.

**[03:46]** No Azure, a subnet vai trabalhar em todas as suas zonas de disponibilidade. Você não vai ter a sua subnet vinculada a uma AZ específica. Você vai vincular a AZ à sua instância. Então, diferente também de como funciona na AWS, a subnet é criada e vai funcionar em todas as zonas de disponibilidade. Não vai ter o mesmo comportamento da AWS, onde você cria a subnet vinculada às AZs. Bom, esse é o conceito que você precisa entender de subnet, utilizando a VNet. Outro ponto muito importante é que quando a gente trabalha com a nossa instância, a gente vai ter também uma network interface, que vai ser a minha placa de rede vinculada à minha máquina virtual.

**[04:48]** Então, a gente vai fazer isso aqui na prática, vai ficar muito claro. Mas entenda essa separação de VNet, subnet e as instâncias e o papel aqui do Security Group atuando como um firewall. Certo? Bom, então agora que você entendeu esses conceitos vamos para a prática criar as nossas redes as nossas subredes e também as máquinas virtuais

---

← [Introdução](../m02-redes-e-maquinas-virtuais/dp17-m02-a01-introducao.md) · [Rede e VNet - Prática](../m02-redes-e-maquinas-virtuais/dp17-m02-a03-rede-e-vnet-pratica.md) →
