---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 10
titulo: "Backend Local"
duracao: "05:25"
status: transcrita
conteudo_id: 286
video_id: "017a9644-9376-4de5-a134-7fdf3b64892d"
temas: []
---

# Backend Local

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Gerenciamento de estado remoto no Terraform](../m10-estado-no-terraform/dp12-m10-a09-gerenciamento-de-estado-remoto-no-terraform.md) · [Backend Remote com PostgreSQL](../m10-estado-no-terraform/dp12-m10-a11-backend-remote-com-postgresql.md) →

## Conteúdo

ARQUIVOS DA AULA
[https://drive.google.com/drive/folders/1z9m-RLXH7q7V5ytfrU5P6_XSrPApTn0U?usp=drive_link](https://drive.google.com/drive/folders/1z9m-RLXH7q7V5ytfrU5P6_XSrPApTn0U?usp=drive_link)

## Transcrição

**[00:00]** Vamos começar aqui. Deixa eu compartilhar aqui a minha tela. Deixa eu abrir aqui. Ok. E eu vou criar aqui uma pasta que vai ser a aula Terraform. Certo? E eu vou abrir aqui. Opa. Entrei na pasta errada. A aula Terraform. Certo? E agora eu vou pegar aqui um projeto inicial, vou pegar um código aqui terraform, deixa eu pegar ele aqui botar aqui o VS Code, certo? Esse código eu vou colocar na plataforma também, mas é um código bem simples, só vou criar aqui um arquivo local, nada demais, certo? Deixa eu botar aqui o meu arquivo main.tf, tudo certo, aqui está ok e beleza. Então, aqui eu tenho um projeto Terraform criando um arquivo e nada mais, nada menos, né? Novamente o código vai estar aí na plataforma. Eu vou vir aqui e vou executar o terraform init, certo? Aí eu vou vir aqui, vou executar dessa forma aqui criei aqui é o meu projeto na criei aqui o meu arquivo tá aqui ó conteúdo de boa se eu olhar aqui ele criou o terraform.tfstate mas, cara, eu vou fazer aqui uma alteração

**[01:47]** eu vou colocar agora, aqui seguindo a estrutura da documentação aqui que eu vou voltar lá para te mostrar está aqui, olha olhando aqui a documentação eu tenho como utilizar o bloco Terraform Settings para mudar a persistência desse estado do meu projeto, alterando aqui o back-end. E aqui eu vou pegar esse cara e vou fazer a mesma coisa. Se eu botar aqui dessa forma, que está lá na documentação. Opa, não copiei corretamente. Vou alterar aqui. Vou colocar dessa forma.

**[02:34]** O que vai acontecer? Dessa forma aqui, eu não estou fazendo nada diferente. Está aqui terraform, tfstate, o diretório corrente, nada diferente ó tá aqui terraform tfstate o diretório corrente é exatamente o arquivo que eu tô já utilizando por padrão se eu executar aqui um init ó nada muda executa aqui um apply né ele vai vir aqui vai utilizar o tfstate beleza tá aqui tfstate backup nada diferente do que eu já não tinha feito mas agora eu vou fazer o seguinte eu vou mudar ao invés de utilizar terraform tfstate eu vou botar aqui estado do projeto certo e aí eu vou executar novamente o init. E deixa eu ver aqui.

**[03:27]** Ah, ele viu que eu alterei aqui a persistência, a configuração de persistência. E ele manda eu executar o init e executar aqui o migrate state. Tinha esquecido de botar essa flag aqui. Então, agora, eu estou migrando o estado do meu projeto, do terraform tfstate lá para o estado.tfstate. Executo aqui, ele vai perguntar se eu quero realmente copiar ou quero começar de um vazio, no caso, eu quero copiar. ou quero começar de um vazio no caso eu quero copiar e se eu der aqui um clear e voltar aqui para o meu diretório eu tenho aqui ó estado do projeto.tfstate e aqui eu tenho terraform tfstate se eu deletar esses dois aqui agora não tem problema porque porque agora o meu projeto a minha persistência do estado tá lá no estado.tfstate então por algum motivo se você quiser mudar a persistência do seu projeto do arquivo terraform e tefstate quiser colocar em algum outro lugar você vai fazer dessa forma aqui ó alterando o back-end colocando o local que você vai continuar trabalhando com persistência local mas você vai mudar ali o diretório você especifica ali o diretório tá tudo certo vai funcionar de boa mas lembrando o seguinte, se você remover o arquivo e der um Apply novamente, ele considera que é um projeto novo porque perdeu o estado, certo?

**[05:12]** Então, dessa forma, você vai mudar o diretório, mas ainda tem o risco de você perder o estado porque você pode remover o arquivo e você não está trabalhando de forma distribuída, você não vai trabalhar de forma colaborativa.

---

← [Gerenciamento de estado remoto no Terraform](../m10-estado-no-terraform/dp12-m10-a09-gerenciamento-de-estado-remoto-no-terraform.md) · [Backend Remote com PostgreSQL](../m10-estado-no-terraform/dp12-m10-a11-backend-remote-com-postgresql.md) →
