---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Provisioners"
aula: 2
titulo: "Ponto importante antes de usar provisioner"
duracao: "02:11"
status: transcrita
conteudo_id: 262
video_id: "65f6b387-af31-434d-8a26-a9eb9d1fb848"
temas: []
---

# Ponto importante antes de usar provisioner

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Provisioners](dp12-m06-provisioners.md)

← [Introdução](../m06-provisioners/dp12-m06-a01-introducao.md) · [Local-Exec](../m06-provisioners/dp12-m06-a03-local-exec.md) →

## Transcrição

**[00:00]** Mas antes de avançar no assunto de Provisioner, eu quero chamar a sua atenção aqui. Porque o Provisioner, apesar de ser um recurso no Terraform que ajuda você a configurar, fazer instalação, executar um script ali na sua VM, no seu recurso que está sendo ali criado, é importante que você utilize ele só em último caso. Por quê? Porque o Terraform não tem um controle total sobre a execução desse setup, desse script, desse comando, lá dentro do recurso. Existem algumas opções, dependendo do cloud provider que você está utilizando. No caso do EC2 na Amazon, você pode utilizar o UserData ou o UserData Base64, onde você consegue pegar um script, pegar um comando, passar ele parametrizado e executar numa boa.

**[00:55]** Aí é um recurso da AWS. No Azure, você tem o Custom Data. Então, se você está criando uma máquina virtual no Azure e quer executar algum script de instalação, de inicialização, você pode utilizar esse cara. No GCP, você tem o metadata. Então, você também pode utilizar esse cara para inicializar a sua máquina virtual. E, para você utilizar de forma muito mais eficiente, você tem o Ansible. para você utilizar de forma muito mais eficiente, você tem o Ansible. Lembrando que o Terraform tem como objetivo ser uma ferramenta de infraestrutura como código para provisionar ambiente e o Ansible para configurar. Então, a melhor prática mesmo é você fazer essa combinação de Terraform e Ansible.

**[01:41]** A gente vai ver isso mais na frente, quando estiver falando sobre Ansible, como combinar esses dois para fazer o setup perfeito ali, mas você pode utilizar o Provisioner, evite, assim, use só realmente um último caso e dependendo do Cloud Provider você pode utilizar essas opções que eu acabei de falar. Dito isso, eu quero te mostrar agora os três tipos de provision. O local, o remote exec e o file.

---

← [Introdução](../m06-provisioners/dp12-m06-a01-introducao.md) · [Local-Exec](../m06-provisioners/dp12-m06-a03-local-exec.md) →
