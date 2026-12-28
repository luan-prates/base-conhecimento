---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 19
titulo: "NAT gateway"
duracao: "07:09"
status: transcrita
conteudo_id: 11790
video_id: "6785efa2-3df5-4b1c-8f50-bba6cd6026ee"
temas: []
---

# NAT gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Bastion host](../m03-aws/f314-m03-a18-bastion-host.md) · [Security group](../m03-aws/f314-m03-a20-security-group.md) →

## Transcrição

**[00:00]** O NAT Gateway, ele cria uma conectividade com a internet só que apenas de saída. Ele não vai criar um IP público para a sua máquina EC2 ou para qualquer outro dispositivo de infraestrutura que você vai utilizar na AWS. Ele, na verdade, vai utilizar um IP vinculado ao NAT, que é público, para fazer esse acesso à internet. Então, basicamente, o que vai acontecer? Eu vou pegar aqui, deixa eu ver se eu acho aqui o NAT Gateway. Cadê? Cadê? Cadê? Cadê? Cadê? Cadê? Deixa eu ver aqui, elementos de rede. Cadê? Aqui ó, pera aí, deixa eu ver se eu acho ele aqui.

**[00:49]** Aqui, eu vou utilizar o NAT Gateway aqui vinculado na minha subnet pública, para quê? Para eu, deixa eu tirar aqui, para ficar melhor, para quê? Para eu vir da minha EC2 ao NAT Gateway e o NAT Gateway vai fazer esse redirecionamento para a internet. O NAT Gateway vai ser o responsável por fazer esse trânsito aqui, certo? Então, eu vou criar o NAT Gateway na minha subnet pública e vincular ele na minha Route Table privada. Vamos fazer isso aqui. Eu vou vir aqui, cadê? Em VPC, criar o NAT Gateway, certo? Crio aqui o NAT Gateway, e aí eu coloco, ó, FC NAT Gateway, vou botar aqui meu NAT Gateway, meu NAT Gateway, certo?

**[01:46]** E aí, eu tenho que vincular ele a uma subnet, certo? Que no caso vai ser a minha subnet, opa, cadê aqui, NAT Gateway Settings, tá aqui, verdinha, cadê a minha subnet? Ah, tá aqui, putz, eu não estava enxergando. Vou botar aqui na minha subnet pública, tenho que colocar aí na subnet pública, eu vou especificar o tipo de conectividade, que vai ser, no caso, público, certo? E aqui, eu vou, no caso, como é público, eu tenho que alocar um IP, um IP público, ele vai alocar aqui para mim, e aí eu vou criar o meu NAT Gateway, certo? Ele demora um pouquinho para ser criado, aqui, ó, ele está em impending, demora um pouquinho, mas enquanto ele está criando, eu já posso pegar aqui a Route Table, no caso, a privada, já está aqui associado, eu vou adicionar aqui uma rota, e aí, eu vou editar aqui a rota, adicionar, justamente, a saída, de qualquer chamada que seja um IP diferente que está aqui na minha rede local, e aí eu vou, ao invés de colocar o Internet Gateway, eu vou colocar o NAT Gateway, que é, justamente, esse que eu criei.

**[03:05]** Vem aqui, salvo, e agora, a minha rede, a minha subnet privada, ela sabe acessar a Internet, mas só de saída, para poder instalar pacote, e por aí vai. Então, aqui, eu vou colocar o meu NAT Gateway vinculado à Route Table, já fiz, e agora, eu venho aqui em NAT Gateway, ainda está em impending, deixa ele terminar aqui, para a gente poder fazer o teste. E, ó, eu tenho agora ele disponível, vamos fazer o teste agora. Aqui, ó, antes tinha dado errado, vamos executar aqui o Update Update, ah lá, ó, agora ele funcionou. Eu consegui, ó, vir aqui e fazer todo o processo de atualização dos repositórios.

**[03:55]** Eu posso, inclusive, deixa ele terminar aqui, eu posso, inclusive, executar aqui, ó, um sudo apt install, vou botar aqui um yes, vou botar aqui o nginx, executa aqui, nginx, tá, beleza, ele vai fazer aqui a instalação. Só que o que vai acontecer? Deixa ele terminar aqui a instalação, mas ele vai ser acessível só internamente na minha rede da AWS. Esse carinha aqui, né, esse cara aqui que eu acabei de criar, que está na privada, ó, se eu pegar esse IP aqui e tentar acessar, não vai rolar, ele não vai conseguir acessar, eu não vou conseguir acessar, por quê?

**[04:42]** Porque ele está vinculado com o NAT Gateway apenas, então ele só consome a internet, ele não disponibiliza o acesso pela internet a ele. Vamos ver aqui, né, e executar, deixa eu sair aqui, ó, um exit, eu estou agora na minha EC2 pública, no caso aqui no meu bastion host, eu estou nessa máquina aqui, quando eu tentar agora executar um call, por exemplo, deixa eu ver se ele está instalado, está instalado sim, se eu pegar aqui, ó, um call e executar http://, colocar aqui o IP, cadê? Ah, aqui eu botei o IP público, não pode, eu coloquei aqui o IP público, no caso eu tenho que botar o IP privado, esse carinha aqui, mas se eu vir aqui, ó, e colocar aqui faz certo que dá certo, ah lá, eu consigo acessar a página, mas nessa máquina que está pública, eu já posso fazer diferente, eu posso vir aqui, ó, apt, opa, sudo apt update, vou botar aqui sudo apt install, aí eu boto aqui o yes, e vou dar a instalação do Andinex, ele vai fazer aqui o update, vai fazer ali o install, e aí eu botei acesso ao Andinex, que está na EC2 pública, certo?

**[06:18]** Deixa eu ver aqui, ok, deixei executar, beleza, dá um progresso aqui em 99%, ok, fechado. Então agora, se eu acessar a minha máquina pública, minha EC2 pública, cadê? Ah lá, aí sim eu consigo rodar, acessar o Andinex, eu tenho o Andinex rodando nas duas máquinas, mas só uma eu posso acessar porque ela está pública.

---

← [Bastion host](../m03-aws/f314-m03-a18-bastion-host.md) · [Security group](../m03-aws/f314-m03-a20-security-group.md) →
