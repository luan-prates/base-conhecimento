---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 10
titulo: "Net acl db"
duracao: "05:23"
status: transcrita
conteudo_id: 417
video_id: "e9b9f1c1-dde7-4c76-9baf-d50927fa8de6"
temas: []
---

# Net acl db

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [SG db](../m08-laboratorio-handson-01-terraform/dp14-m08-a09-sg-db.md) · [EC2 criação](../m08-laboratorio-handson-01-terraform/dp14-m08-a11-ec2-criacao.md) →

## Transcrição

**[00:00]** Vamos começar aqui, como base, pela regra, pela estrutura da pública. Deixa eu pegar aqui o primeiro bloco de Ingress. Cadê o ímã aqui mais para baixo? Aqui no caso eu vou botar privada privada aqui no caso bota também vincuado para privada dessa forma aqui eu vou fechar o bloco para não dar erro e eu coloco aqui também aqui não tá certo e aqui no caso eu vou pegar e vou botar privada beleza tão simples quanto isso aqui beleza agora vou colocar aqui as minhas regras o ingress vou colocar aqui bombo DB e aí eu vou colocar aqui a 27017 botar aqui 110, vou botar aqui 22, vou botar aqui a 22, vou adicionar aqui as portas efêmeras, vou encerrar aqui o meu ingress, vou botar aqui, ó, 1024, aqui 65535 dessa forma vou ter aqui portas efêmeras dessa forma aqui e agora eu vou

**[01:53]** colocar aqui as regras de egress aqui 1024 65535 e aqui embaixo eu vou começar pelas portas efêmeras certo aí vou começar aqui com a TCP e aí eu vou colocar aqui no caso 120 110 é isso aí aqui no caso vou botar a 100 portas efêmeras, vou colocar aqui 1024. Opa, 65535. Certo? Aí eu vou copiar aqui vários outros. Vou botar aqui HTTP.

**[02:39]** Vou botar aqui 110. Vou botar aqui 80, daqui 80, aqui também a 80, certo? HTTPS vou botar aqui também, HTTPS 120, vou botar aqui 443, vou botar aqui 4433 e aqui eu vou botar os dois de DNS certo, DNS aqui 130, vou botar aqui 53, 53 aqui 53 53 aqui eu vou botar aqui no caso vaihas a minha network acr e o security group aqui na cadeia o security group aqui do banco de dados agora eu venho aqui e vou executar terraform apply vamos ver o que vai acontecer inclusive olha aqui eu não tinha executado a criação do security group ele identificou aqui

**[04:21]** que na verdade são dois elementos é a network acl privada e também cadê o security group mas não tem problema beleza yes executo ele vai e cria aqui para mim eu cheguei terminar de criar a lá criou aqui para mim beleza agora se eu vir aqui agora se eu vir aqui na minha ACR tenho aqui criado tanto a pública quanto a privada se eu vir aqui em Security Group tenho a web e tenho aqui também a do banco de dados show de bola então agora eu criei toda essa infraestrutura aqui de rede na inclusive o que não estava mapeado aqui foi a parte de Security Group e de Network ACR e agora falta a cereja do bolo que são as duas máquinas a máquina com aplicação em Python que eu vou colocar aplicação em Python e também o banco de dados MongoDB então agora a gente vai trabalhar com as EC2

---

← [SG db](../m08-laboratorio-handson-01-terraform/dp14-m08-a09-sg-db.md) · [EC2 criação](../m08-laboratorio-handson-01-terraform/dp14-m08-a11-ec2-criacao.md) →
