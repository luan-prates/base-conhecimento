---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Variables"
aula: 1
titulo: "Introdução"
duracao: "03:59"
status: transcrita
conteudo_id: 245
video_id: "fd9bdb83-ab21-428f-972d-a31de955b0b4"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Variables](dp12-m03-variables.md)

← [Organizando o Projeto](../m02-momento-hands-on-01/dp12-m02-a05-organizando-o-projeto.md) · [String](../m03-variables/dp12-m03-a02-string.md) →

## Transcrição

**[00:00]** Bom, então agora... Bom, então você já conseguiu dar o seu primeiro passo criando um projeto, entendendo os conceitos de resource, de data source, variables, output, providers. A gente utilizou tudo nesse último projeto. Mas vamos entender agora um pouquinho o uso das variáveis, o variable. A gente já viu que com as Variables é possível criar um reaproveitamento no projeto, você consegue criar parâmetros para modificar o seu projeto Terraform, mas a gente fez ali de uma forma muito simples, só colocando valor, colocando no máximo um default, e dá para fazer muito mais coisa com variables. Existem outros tipos de variáveis que você pode determinar. A gente vai ver isso agora. Só que antes da gente ver o uso de variáveis, eu não vou mexer aqui com nada de nuvem. Não vou subir máquina virtual, não vou subir cluster Kubernetes, não vou fazer nada disso.

**[01:02]** Eu vou utilizar aqui um outro provider, um outro resource que eu posso utilizar no Terraform muito mais simples para ver o uso dessas variáveis. Eu vou entrar aqui na página do Terraform, certo? E deixa eu abrir aqui na outra página, beleza? Vou colocar aqui terraform.io, ou melhor registre. Deixa lá no terraform.io ou melhor registry deixa lá no terraform.io deixa ele entrar aqui pra gente ver qual que nós vamos utilizar agora mas já adiantando eu vou utilizar aqui o local file nada mais é do que a criação de um arquivo então eu vou utilizar esse resource parametrizar ele com variáveis e ver esses tipos de variáveis que dá para utilizar. Então, aqui, ó, eu vou em Registry, poderia ter ido direto em registry.terraform.eu, e eu vou colocar aqui, ó, local.

**[01:57]** Local já vai aparecer. Deixa eu completar aqui local. Ah, tá aqui, ó. Local. Beleza. Ab vou completar aqui local, ah, tá aqui, ó, local, beleza, abriu aqui, entrar aqui em documentação e eu vou utilizar esse recurso aqui, ó, local file, e nada mais é do que a criação aí de um arquivo, então vem aqui, ó, já vou copiar aqui, vou abrir o meu terminal, certo, vou abrir aqui o VS Code, ok, e aqui eu vou criar um arquivo main.tf simples não preciso nem colocar provider nada disso certo ele já vai funcionar ele já vai ver que é aqui da própria hashcorp então já sabe qual o provider que vai ser utilizado eu vou colocar aqui, conteúdo eu posso botar aqui, conteúdo do arquivo e aqui eu boto o caminho que no caso vai ser aqui vou botar aqui o diretório corrente mesmo vou botar arquivo.txt dessa forma assim assim simples desse jeito e aqui eu salvo vem aqui no terminal terraform init ele vai baixar pra mim o plugin foi aqui e baixou aqui o plugin deixa eu executar agora terraform apply aí vai falar aqui ó, vai criar o arquivo da um yes beleza é rapidinho né tá querendo tudo local por isso que eu vou utilizar inclusive esse exemplo para focar aqui realmente nos recursos de variáveis e tá aqui ó conteúdo do arquivo

**[03:42]** conteúdo do arquivo se alterar aqui ele vai alterar também o conteúdo tá então nós vamos utilizar essa estrutura aqui para montar os exemplos de uso de variáveis depois a gente monta algo mais complexo mas vamos focar aqui só no uso de variáveis

---

← [Organizando o Projeto](../m02-momento-hands-on-01/dp12-m02-a05-organizando-o-projeto.md) · [String](../m03-variables/dp12-m03-a02-string.md) →
