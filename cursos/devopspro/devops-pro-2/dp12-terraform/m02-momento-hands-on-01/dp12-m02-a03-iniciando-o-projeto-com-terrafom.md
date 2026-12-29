---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Momento Hands On 01"
aula: 3
titulo: "Iniciando o Projeto com Terrafom"
duracao: "04:15"
status: transcrita
conteudo_id: 242
video_id: "cb7541b3-613e-46d3-afa9-508effe77773"
temas: []
---

# Iniciando o Projeto com Terrafom

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Momento Hands On 01](dp12-m02-momento-hands-on-01.md)

← [Criando o Projeto no Terminal Web](../m02-momento-hands-on-01/dp12-m02-a02-criando-o-projeto-no-terminal-web.md) · [Criando o Projeto com Terraform](../m02-momento-hands-on-01/dp12-m02-a04-criando-o-projeto-com-terraform.md) →

## Transcrição

**[00:00]** Bom, então agora a gente vai começar a criar aqui o projeto com o Terraform. Mas antes eu vou fazer o seguinte, eu vou voltar aqui e vou destruir toda essa infraestrutura que eu fiz aqui. Eu vou deletar, cadê? Lá em Networking, vou aqui no Firewall, vou deletar aqui esse Firewall, certo? Vou deletar aqui. O Droplet vou deletar aqui também, vou destruir, certo? Vou deletar aqui o droplet vou deletar aqui também vou destruir certo? aqui, beleza a chave ssh eu vou manter, certo? beleza, então agora já deletei aqui, pra criar o projeto, pra criar a nossa infraestrutura como código, eu vou utilizar o Terraform.

**[00:49]** E para criar esse projeto com o Terraform, eu vou utilizar aqui o VS Code. Você pode utilizar o editor que você quiser. Pode utilizar Vim, Sublime, Atom, bloco de notas. O que você quiser utilizar, não tem problema nenhum. Eu vou abrir aqui o meu terminal, vou entrar aqui no diretório aula, certo? Diretório vazio e vou abrir aqui o VS Code. Eu estou utilizando aqui o WSL2, então estou trabalhando no ambiente Linux dentro do Windows. Você pode utilizar no Linux, pode utilizar no Windows, não tem problema nenhum. O importante é que você tenha o Terraform instalado, como está aqui, Terraform Version. Estou utilizando aqui a versão 1.3.6 e um editor de texto que você quiser. Novamente, eu vou utilizar aqui o VS Code. Se você estiver utilizando o vs code também eu recomendo que você utilize essa extensão aqui a extensão terraform aqui ó essa extensão aqui cadê cadê cadê aqui ó essa extensão aqui é não é aqui deixa eu ver são tantas extensões deixa eu ver aqui são tantas extensões, deixa eu ver aqui, essa extensão aqui, Rascorp Terraform, no caso eu vou instalar ela aqui, eu não tenho instalada, então eu recomendo que você use essa extensão, eu tenho o link dela aqui, deixa eu até abrir aqui, Rascorp Terraform, eu vou colocar o link aí embaixo na plataforma com o marketplace da Microsoft para você instalar.

**[02:28]** Que é bem mais fácil do que ficar procurando aqui que nem eu fiz. Porque tem várias extensões como você pode ver aqui. Mas beleza, ele está instalando aqui. Ok, eu vou utilizar ela já aqui, já está instalada. utilizar ela já aqui já está instalada e como eu vou trabalhar aqui com a digital ocean eu preciso ver lá o provider da digital ocean que vai ser utilizado para criar o projeto então para verório de providers do Terraform. Se eu vir aqui embaixo, tem AWS, Oracle, Azure, Kubernetes, Alibaba.

**[03:16]** Tem aqui uma porrada. Se eu botar aqui em browser providers, ele me mostra aqui ainda mais. Tem Kubernetes, tem aqui o real me nomad inclusive eu posso instalar os oficiais os patins e os community eu recomendo que você sempre utilize aqui oficial ou parte da community pode ser qualquer um fazendo então tem que tomar cuidado dá uma olhada no projeto ver se é confiável certo e eu no caso vou utilizar aqui a digital ou chamo a ver aqui digital ou chamo beleza esse carinho aqui ó no caso ele é um partner tá tudo certo e aqui tem a documentação para começar o projeto. Beleza? Então, apresentada aqui o VS Code, a extensão, apresentada aqui o Terraform Registry e o provider que nós vamos utilizar, vamos começar o projeto.

---

← [Criando o Projeto no Terminal Web](../m02-momento-hands-on-01/dp12-m02-a02-criando-o-projeto-no-terminal-web.md) · [Criando o Projeto com Terraform](../m02-momento-hands-on-01/dp12-m02-a04-criando-o-projeto-com-terraform.md) →
