---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01"
aula: 1
titulo: "Introdução"
duracao: "03:34"
status: transcrita
conteudo_id: 387
video_id: "16aa09bc-0221-413b-a59b-4a7cb5e22af4"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01](dp14-m07-laboratorio-handson-01.md)

← [Network Acl](../m06-vpc-e-redes/dp14-m06-a14-network-acl.md) · [IAM](../m07-laboratorio-handson-01/dp14-m07-a02-iam.md) →

## Transcrição

**[00:00]** Show de bola, você já aprendeu então quais são os elementos básicos de rede, segurança na AWS e também como rodar suas máquinas EC2 no ambiente da AWS. Mas vamos fazer o seguinte, vamos colocar isso agora em prática, montando um laboratório, hands-on, com tudo isso que a gente aprendeu até agora, IAM, VPC, EC2, vamos colocar uma aplicação para rodar no ambiente da AWS? Então eu tenho o seguinte aqui, Eu tenho esse cenário aqui, nosso primeiro hands-on, onde nós vamos montar essa solução aqui completa, buscando utilizar aqui o IAM, utilizar os conceitos de VPC. Então, eu quero que você faça o seguinte. Nós temos aqui a empresa Avengers, talvez, né?

**[00:45]** E nessa empresa nós vamos ter ali um grupo de administradores, onde eu vou ter o administrador da conta da AWS e vou ter também os usuários, que vão ser os engenheiros cloud. E aí eu tenho o Tony Stark e a Natasha Romanoff, certo? Pegando aí a referência dos Vingadores. Então, vamos fazer o seguinte, vamos montar essa estrutura de usuários com as permissões necessárias para montar essa solução. Ou seja, o administrador vai ser administrador, vai ser administrador da AWS. Mas os engenheiros cloud, eles só devem ter a permissão necessária para criar essa solução aqui, para montar essa solução na AWS, que vai ser uma rede simples, um VPC, com duas subnets, uma pública e uma privada, com route table, NAT gate e tudo que tem direito security group network acl e essa solução vai executar uma aplicação escrita em python que é o rotten potatoes você provavelmente já viu aqui no devops pro essa solução se não viu vou botar embaixo todos os detalhes dessa aplicação e aqui um banco de dados MongoDB na subnet privada, já que eu só vou acessar mesmo a aplicação.

**[02:09]** Então tem que ter toda essa conectividade, toda essa estrutura para rodar a aplicação no ambiente da AWS. Fabrício, setup como é que eu faço? Eu vou instalar o Python, rodar a aplicação no ambiente da EC2, instalar o MongoDB. Para simplificar o setup, nós vamos utilizar aqui containers docker. Então, você pode utilizar containers sem problema nenhum. Colocar simplesmente o docker nas duas máquinas EC2 e rodar um container fazendo essa comunicação. Certo? Cenário simples, colocando em prática tudo o que você aprendeu até agora. É importante o seguinte, os próximos vídeos vão ser mostrando como eu fiz aqui essa solução do IAM até a EC2 nas redes, nas subnets.

**[02:58]** É importante o seguinte, tenta fazer sozinho. Tenta pegar esse conhecimento que você teve até agora implementa sozinho implementa sozinha ver se você consegue fazer funcionar e caso você não consiga ou se você quiser revisar depois aqui junto comigo assiste o vídeo mas tenta fazer primeiro sem assistir os vídeos para você se desafiar beleza mas vamos lá então agora vamos implementar esse cenário aqui com a nossa VPC os elementos de rede o s2 e também os nossos usuários e grupos de usuários

---

← [Network Acl](../m06-vpc-e-redes/dp14-m06-a14-network-acl.md) · [IAM](../m07-laboratorio-handson-01/dp14-m07-a02-iam.md) →
