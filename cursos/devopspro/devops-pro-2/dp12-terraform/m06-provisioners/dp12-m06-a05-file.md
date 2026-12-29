---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Provisioners"
aula: 5
titulo: "File"
duracao: "04:10"
status: transcrita
conteudo_id: 265
video_id: "d39e7b96-8f0a-4c83-a512-cb8f0eecd65e"
temas: []
---

# File

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Provisioners](dp12-m06-provisioners.md)

← [Remote-Exec](../m06-provisioners/dp12-m06-a04-remote-exec.md) · [Funções](../m07-funcoes-e-expressoes/dp12-m07-a01-funcoes.md) →

## Transcrição

**[00:00]** Agora eu vou te mostrar o File. O que o File faz? Ele pega um arquivo que está local na sua máquina ou na máquina que está executando o projeto e copia para o recurso, no caso aqui o Droplet, a máquina virtual. Eu vou manter aqui o Remote Exec, porque eu vou fazer a execução remota. Só que agora, ao invés de utilizar aqui esse Inline para fazer a execução, eu vou pegar esse conteúdo aqui e vou criar um arquivo shell. Vamos colocar aqui, arquivo de instalação, instalação.sh. Vou colocar aqui no arquivo shell, certo? Vou editar aqui, beleza, deixa eu colocar mais para cá, ok, vou colocar aqui também, barra bin barra bash, arquivão shell padrão e aqui eu vou adicionar certo? E aqui eu defino o source vai ser oinho. Instalação.

**[01:46]** E destination. É o destino. Lá na minha máquina remota. Eu vou botar aqui. Barra root. Barra. Arquivo. Instalação. Vou botar no home lá. Do root. Beleza? E aqui. Eu mato esse cara. E eu vou fazer o seguinte, eu vou adicionar aqui o chmod para alterar aqui a permissão do arquivo que vai estar lá agora na máquina remota, poder executar aqui esse arquivo e vou colocar aqui também a execução do arquivo root, barra, deixa eu copiar aqui que é mais fácil.

**[02:37]** Aí dessa forma o que vai acontecer? Eu vou copiar esse arquivo shell que eu criei e vou executar ele depois remotamente. Vou voltar para o meu terminal, vou executar o terraform destroy, porque se eu executar o apply novamente ele não vai fazer. Então, yes. Basicamente eu vou ter o mesmo resultado, porque eu vou executar o mesmo comando, só que agora com um arquivo que vai estar lá na máquina, fazendo essa cópia utilizando o provisioner file. Beleza, vem aqui, terraform, apply, yes, ele vai fazer a criação e vai executar o remote exec agora utilizando o arquivo combinando o provision connection, porque eu agora utilizando o arquivo combinando. O Provisional Connection, porque eu estou utilizando o Connection, utilizando o File e também o Remote Exec.

**[03:32]** Olha lá, terminou. Mesma coisa, mesmo resultado, com as mesmas instruções, só que agora utilizando o script e não simplesmente com o Remote Exec colocando os comandos. Então, essas são as formas de você fazer uma configuração utilizando o Terraform. Lembrando, evite ao máximo utilizar o Provisioner. Não é a melhor forma de fazer isso. A melhor forma é utilizando os recursos do Cloud Provider que você está utilizando, que você está adotando, ou, melhor ainda, utilizando o Ansible.

---

← [Remote-Exec](../m06-provisioners/dp12-m06-a04-remote-exec.md) · [Funções](../m07-funcoes-e-expressoes/dp12-m07-a01-funcoes.md) →
