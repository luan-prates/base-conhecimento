---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 10
titulo: "Conectividade entre EC2"
duracao: "07:30"
status: transcrita
conteudo_id: 382
video_id: "486a0352-ef24-4260-8ec3-58175a4f73e1"
temas: []
---

# Conectividade entre EC2

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Route Table](../m06-vpc-e-redes/dp14-m06-a09-route-table.md) · [Nat Gateway](../m06-vpc-e-redes/dp14-m06-a11-nat-gateway.md) →

## Transcrição

**[00:00]** Agora eu vou fazer o seguinte, eu quero conectar a minha máquina, a minha máquina EC2, que eu tenho acesso público, a minha máquina privada, que está lá na minha rede, que está lá na minha subnet aqui, privada. Eu quero ter acesso a esse cara. Será que rola? Será que eu consigo fazer isso vamos dar uma olhada primeira coisa que eu tenho que fazer é vir aqui e vincular fazer uma cópia na verdade eu vou usar aqui o cps, security copy, certo?

**[00:53]** E agora, o que eu vou fazer aqui? Eu vou, opa, security copy, o scop, e eu vou especificar aqui a minha chave que eu vou utilizar, aula pen e vou jogar lá para o meu servidor. Então vou pegar aqui a minha posso botar aqui o mesmo cara, posso botar aqui a mesma chave né e fazer uma cópia lá no meu servidor deixa eu colocar ele aqui cadê aqui o endereço dele eu vou botar aqui na minha s2 abrir aqui uma outra janela certo beleza cadê cadê cadê aqui o ip na minha pública vou pegar aqui o ip certo e aí eu vou colocar aqui o barra home, barra ubuntu, barra ponto ssh, barra aula.pen.

**[02:15]** Vou executar. Vai fazer a cópia aqui. E agora eu vou acessar a minha máquina. Opa, cadê aqui? O ssh está aqui. vou acessar esse cara, vou dar um ls aqui barra ponto SSH, tá lá ó, a minha chave. Vamos testar agora o acesso à minha máquina privada, certo? Vou pegar aqui a instância e vou botar aqui, ó, o meu IP privado da minha máquina EC2 privada. Vem aqui, SSH, vou botar aqui a minha chave, barra ponto SSH, Barra.ssh Coloco aqui Opa Barra Aula.pen Opa Aula.pen E aqui Eu vou botar o endereço Ubuntu Vamos lá Olha lá Consegui fazer a parada funcionar Beleza? Olha lá, ó Cria, funcionou Então, essa conexão aqui, ó Eu consegui fazer Essa conexão aqui Eu consegui executar perfeitamente Eu consegui conectar aqui a minha máquina EC2 pública e conectei aqui na minha privada.

**[03:51]** Só que tem um detalhe muito importante. Cara, o que acontece aqui? Se eu executar aqui um procedimento normal, quiser aqui executar um procedimento de instalação de qualquer pacote na minha máquina né executando aqui um comando apt-t eu tenho que estar como surdo né eu tenho que botar o surdo que eu tenho que estar como root apt-update na minha máquina privada olha só que interessante. O que vai acontecer? Cara, ele não vai atualizar a lista de repositórios. Por quê? Porque esse carinha, essa máquina EC2, ela está aqui na minha rede privada. Eu não tenho acesso aqui à internet.

**[04:39]** Mas, poxa, eu vou ter que colocar esse cara para poder atualizar os pacotes. Eu vou ter que fazer instalação, eu preciso de internet. Né, lá? Preciso de internet. Pô, beleza, Fabrício. Eu já sei como resolver isso. Como é que eu resolvo isso? É bem mole. O que eu vou fazer agora? Simples. Vem aqui, Route Table. Né? Route Table. agora simples vem aqui no alt table na alt table vem aqui na alt table pública né que tem acesso à internet por vir aqui e putz associa aqui a minha subnet privada né associa aqui salvo de novo, vai dar bom, será que vai dar bom? Vamos ver aqui, se eu der um update, vamos ver aqui, demora um pouquinho para propagar, vamos ver se ele foi, deixa euou aqui o privado e o público.

**[05:45]** Beleza. Deixa eu executar aqui novamente. Update. Demora um pouco para pegar essa configuração. Mas, dessa forma, cara, vai funcionar. Porque eu vou ter acesso aqui, público. Eu vou ter acesso à internet. Mas eu tenho um outro problema dessa forma eu também consigo acessar do lado de fora eu conseguiria acessar essa máquina do lado de fora aqui porque porque eu vinculei a minha subnet privada também aqui ó a minha e ao meu internet gateway né e o internet gateway ele é bidirecional eu tenho acesso tanto de entrada quanto de saída e aí eu vou conseguir fazer aqui o update certo vou conseguir atualizar aqui o meu pacote. Deixa eu ver aqui porque que ele não funcionou. Deixa eu ver aqui. SSH, beleza.

**[06:51]** Aqui eu dou um update. Ah, ele não tá pegando porque eu não tenho aqui o IP público certo eu não coloquei aqui o IP público mas enfim eu conseguiria fazer isso mas para fazer aqui o uso correto que que eu vou ter que fazer eu vou salvar aqui e eu vou inserir um elemento na minha rede que vai ser o NATGator.

---

← [Route Table](../m06-vpc-e-redes/dp14-m06-a09-route-table.md) · [Nat Gateway](../m06-vpc-e-redes/dp14-m06-a11-nat-gateway.md) →
