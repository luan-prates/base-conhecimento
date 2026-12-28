---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 16
titulo: "Internet gateway"
duracao: "02:27"
status: transcrita
conteudo_id: 11787
video_id: "f8a9f815-dc99-41e8-a2e9-27dbfe4bf7b5"
temas: []
---

# Internet gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Ec2 subnet](../m03-aws/f314-m03-a15-ec2-subnet.md) · [Route table](../m03-aws/f314-m03-a17-route-table.md) →

## Transcrição

**[00:00]** Pra criar o meu Internet Gateway, eu vou vir aqui na aba de subnet, aqui no caso na subnet, não, VPC, e aqui embaixo no menu eu tenho Internet Gateway. Aqui eu tô na parte de EC2, aqui na parte de VPC, e aqui eu tenho Internet Gateway, certo? E eu posso criar o Internet Gateway aqui pra mim. Internet Gateway, vou botar aqui FC, meu Internet Gateway, certo? Eu tenho aqui as tags e tal, beleza? Eu crio aqui o Internet Gateway. Aí, ok, criou o Internet Gateway, se eu vir aqui na listagem, ele já tem aqui o Internet Gateway criado, mas olha só que interessante, ele tá com um state de detached, ou seja, eu criei o Internet Gateway, mas em momento nenhum eu vinculei a minha VPC, então eu preciso fazer o attach, eu preciso vincular o meu Internet Gateway a VPC, então eu clico aqui, vem aqui em actions e bota attach to VPC, e aí eu seleciono a VPC, que no caso é o FC minha VPC, que é a VPC que eu criei, e vou atachar aqui, certo? Ele agora atachou, certo? Aqui ó, já tá atachado, se eu vir aqui ó, tá com state attached, então agora eu já tenho conectividade com a internet na minha VPC. Vamos ver se eu consigo agora conectar a internet, consigo acessar via SSH, aí a minha máquina virtual, eu executo

**[01:43]** o comando aqui de novo, pá, e nada acontece. Por quê? Por que que não está acontecendo nada? Porque eu criei ali a Internet Gateway, vinculei a VPC, criei a conectividade de internet da minha VPC aqui, mas eu não instrui, eu não dei o direcionamento de rota da minha subnet pra internet, pra fora dessa rede aqui, eu preciso criar a rota de acesso da minha subnet com o Internet Gateway, e pra isso eu preciso de um outro elemento na minha subnet, aqui na minha solução de VPC, que é o route table.

---

← [Ec2 subnet](../m03-aws/f314-m03-a15-ec2-subnet.md) · [Route table](../m03-aws/f314-m03-a17-route-table.md) →
