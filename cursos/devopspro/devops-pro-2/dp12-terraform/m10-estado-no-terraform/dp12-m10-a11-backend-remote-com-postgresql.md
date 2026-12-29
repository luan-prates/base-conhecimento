---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 11
titulo: "Backend Remote com PostgreSQL"
duracao: "07:39"
status: transcrita
conteudo_id: 287
video_id: "83ff6b73-ed9e-498b-8d05-93758db5b043"
temas: []
---

# Backend Remote com PostgreSQL

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Backend Local](../m10-estado-no-terraform/dp12-m10-a10-backend-local.md) · [Backend Remote com Kubernetes](../m10-estado-no-terraform/dp12-m10-a12-backend-remote-com-kubernetes.md) →

## Transcrição

**[00:00]** Agora, a gente vai ver como trabalhar com o estado do Terraform sendo persistido remotamente num banco de dados PostGri. Aqui, no caso, eu vou utilizar... Eu tenho um serviço aqui, estou utilizando a DigitalOcean. E eu vou utilizar... Coloquei aqui no lugar errado. Mas eu vou utilizar um banco de dados PostGri que eu criei aqui terraform state onde eu tenho aqui a connection string cadê deixa eu pegar aqui connection string eu tenho aqui a connection string do banco de dados e eu vou persistir os dados aqui certo não vou persistir em outro arquivo aqui não vou persistir em nenhum outro diretório então aqui já vai mudar um pouquinho a documentação do postgri também tem lá deixa eu voltar na documentação aqui do terraformer aqui ó eu tenho o pg aqui ó que é o postgree database detalhe muito importante que eu tenho que trabalhar com o postgree a versão 10 ou mais recente aqui no caso se não me engano é a 14 deixou confirmar aqui postgit 15 então de boa posso utilizar aqui sem problema nenhum, então agora deixa eu fazer o seguinte eu vou colocar aqui no vou dar um clear deixa eu dar um terraform destroy, mas eu acho que já ele não fez

**[01:41]** aqui nenhuma alteração eu vou fazer o seguinte eu vou alterar aqui o meu terraform settings, vou colocar Ele não fez aqui nenhuma alteração. Eu vou fazer o seguinte. Eu vou alterar aqui o meu Terraform Settings. Vou colocar aqui o Backend para PG. Certo? Seguindo a documentação aqui. Essa mesma estrutura. Backend PG. E eu coloco aqui a Connection String. Vou copiar só essa estrutura aqui. Para não ter problema de copy and paste zoado e aqui ó eu vou tirar aqui a connection string e vou colocar a connection string que eu tenho aqui do meu serviço certo deixei mostrar aqui a senha ok não tem problema eu depois vou matar esse banco sem problema então aqui ó eu já tenho a connection string aqui do meu back-end do meu remote back-end vou vir aqui terraform init aqui a mesma coisa eu tenho que colocar migrate state beleza ele vai migrar aqui ok e agora eu vou primeiro deixa eu ver se eu tenho aqui o arquivo o estado do projeto deixa eu deletar para a gente não utilizar mais e eu vou executar aqui o terraform apply vamos ver o que vai acontecer ele vai falar que o que vai ser criado ok eu dou um yes ele criou aqui para mim certo dou um clear volto lá no meu projeto e olha aqui que interessante eu tenho aqui o elemento

**[03:28]** que é um recurso meu recurso de infraestrutura aqui o arquivo.txt mas não tem arquivo de estado nenhum aqui não tem nada aqui salvo não tem nenhum arquivo de estado por quê? porque esse cara foi persistido lá no meu banco de dados vamos dar uma ol olhada nele, lá no banco de dados, como é que ficou esse resultado. Eu vou utilizar aqui o DeBive, que é uma ferramenta para poder consultar o PostgreSQL. Você pode utilizar qualquer ferramenta, não tem problema nenhum. Aqui no caso eu vou mostrar o DeBive, que é a que eu normalmente utilizo. Vou colocar o link aí embaixo dele de download e instalação para você utilizar caso você queira, caso você não conheça. E você pode utilizar o client de Postgre que você tiver aí, que você já está acostumado, caso você tenha também.

**[04:15]** Beleza. Está aqui, um debilha. Vou criar aqui uma conexão Postgre, Postgre SQL. Vou pegar lá a connection string, vou pegar aqui a url pegar aqui a url, deixa eu pegar aqui o host, pegar aqui a connection string a despegar que o rosto primeiro certo você pode estar rodando por subir na estação você pode estar rodando em qualquer outro serviço aqui no caso eu estou rodando na estação hoje mas isso não é obrigatório você pode até rodando local na sua máquina em contêiner se é um ambiente de estudo não tem problema nenhum, certo? Só não faça isso no dia a dia no seu ambiente de produção porque você vai estar utilizando um database local. Mas aqui eu vou colocar o seu botar aqui a senha está a conexão do drive vamos ver a conexão beleza conectou ok vou finalizar aqui e aí eu vou ter a conexão aqui com o banco de dados deixa ele abrir aqui beleza tem aqui o schema e olha aqui que legal ele criou o terraform remote state

**[06:01]** que vai ser aqui o meu schema criou as tabelas que no caso são os states, se eu ver aqui os dados tem lá um registro aqui com todos os dados do meu estado, se eu vir aqui agora, trocar aqui meu vs code colocar aqui no meu projeto botar conteúdo novo salvar vou aqui do apply ele vai ler lá e vai falar cara vai ter uma troca eu tô mudando o conteúdo você quer fazer isso quero yes ele vai lá e altera só que dessa forma eu estou trabalhando com o meu estado remoto então agora dessa forma que eu estou trabalhando eu consigo trabalhar com diversos membros da equipe para que cada um consiga e alterar a infraestrutura numa boa eu consigo montar uma pipeline para a construção dessa infraestrutura porque o estado não vai ser persistido ali como um arquivo junto no meu repositório. Eu posso colocar o código num repositório, executar numa pipeline e o estado vai ser salvo ali remotamente de forma distribuída. Eu posso trabalhar com a pipeline e alterar também localmente na minha máquina. Não recomendo muito que você faça isso, já que você vai estar trabalhando com uma pipeline. Coloca a pipeline para executar isso, faz as políticas de pull request e tal, mas dessa forma aqui, você consegue trabalhar profissionalmente seguindo boas práticas tranquilamente.

---

← [Backend Local](../m10-estado-no-terraform/dp12-m10-a10-backend-local.md) · [Backend Remote com Kubernetes](../m10-estado-no-terraform/dp12-m10-a12-backend-remote-com-kubernetes.md) →
