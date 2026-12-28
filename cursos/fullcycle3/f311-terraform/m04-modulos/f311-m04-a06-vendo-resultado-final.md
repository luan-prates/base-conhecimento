---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Módulos"
aula: 6
titulo: "Vendo resultado final"
duracao: "03:28"
status: transcrita
conteudo_id: 7323
video_id: "cf3ac95a-1c31-4b1f-9e51-4f26ec0bbb10"
temas: []
---

# Vendo resultado final

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Módulos](f311-m04-modulos.md)

← [Criando nosso cluster com Modules](../m04-modulos/f311-m04-a05-criando-nosso-cluster-com-modules.md) · [Falando sobre o tfstate](../m05-backend-remoto/f311-m05-a01-falando-sobre-o-tfstate.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora, como você pode ver aqui, nós criamos aqui o nosso cluster com esse nosso módulo aqui, com os dois módulos que a gente acabou criando utilizando o Terraform. Para você não falar que eu tô com conversinha para o seu lado, você pode ver o nosso cluster aqui rodando no próprio EKS da Amazon, legal? Agora, o que a gente aprendeu com isso, galera? O que a gente aprendeu no final das contas é que, quando você acabar trabalhando com módulos aí no Terraform, as coisas começam a ser facilitadas pra gente. E o porquê que eu digo isso pra você? Porque os módulos sempre vão diminuir, os módulos, eles vão diminuir a quantidade de cólio que você vai digitar. E o que eu sempre falo aqui pra vocês? Seguinte, vá no registry do Terraform, procure os módulos, principalmente os providers com os módulos oficiais, para que você consiga sair utilizando. Obviamente que tudo que a gente criou aqui funciona, tudo bonitinho, mas com certeza os módulos oficiais, eles vão ser sempre, vão dar mais opções de configuração aqui pra você. De uma forma ou de outra, olha que bonitinho no final das contas aqui, 17 linhas e a gente já consegue subir um cluster Kubernetes. A gente sabe que por trás das coisas, tem muita regrinha aqui, que a gente acabou colocando um monte de resources, mas no final das contas, quem for utilizar esses nossos

**[01:44]** dois módulos, vão trabalhar simplesmente dessa forma. Uma outra coisa que eu não tinha mostrado, ele gerou pra gente aqui o nosso kube-config, caso a gente precisasse usar pra logar no nosso EKF, e agora o que eu vou fazer agora aqui pra gente, é dar um terraform destroy, e se eu dou um terraform destroy, ele vai apagar tudo. Porém, contudo, todavia, entretanto, eu não vou dar um destroy ainda, porque no nosso próximo vídeo, eu vou falar sobre um assunto extremamente importante, que faz todo o sentido, principalmente quando você quer garantir mais segurança, em relação a que você não vai perder esse camarada aqui, o terraform state.

**[02:36]** Cadê o nosso terraform state aqui? Esse cara aqui, no final das contas, ele vai nos ajudar sempre a conseguir garantir que tudo vai estar funcionando nos trinques, e se você perder, no final das contas, esse arquivinho aqui, o terraform não sabe mais sobre o que as coisas estão acontecendo, ou seja, ele não sabe mais o estado do seu cluster, e é por conta disso que a gente vai aprender algumas manhas aqui, porque vai facilitar a vida, principalmente, inclusive, se você estiver trabalhando com terraform, com outros parceiros, dentro da sua equipe, de forma geral. Maravilha? Então vamos lá, vamos falar aí sobre o terraform state, como é que a gente vai trabalhar.

---

← [Criando nosso cluster com Modules](../m04-modulos/f311-m04-a05-criando-nosso-cluster-com-modules.md) · [Falando sobre o tfstate](../m05-backend-remoto/f311-m05-a01-falando-sobre-o-tfstate.md) →
