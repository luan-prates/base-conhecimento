---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Gerenciamento do Ciclo de Vida do Terraform"
aula: 1
titulo: "Introdução"
duracao: "01:04"
status: transcrita
conteudo_id: 290
video_id: "2e181b0f-4935-47ad-b663-d4509cd8443d"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Gerenciamento do Ciclo de Vida do Terraform](dp12-m11-gerenciamento-do-ciclo-de-vida-do.md)

← [Parametrização do Backend](../m10-estado-no-terraform/dp12-m10-a13-parametrizacao-do-backend.md) · [Create before destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a02-create-before-destroy.md) →

## Conteúdo

ARQUIVOS DA AULA
[https://drive.google.com/drive/folders/1OZNtGRCgi9uVqEfiyfjRg1pgg34QaWaz?usp=drive_link](https://drive.google.com/drive/folders/1OZNtGRCgi9uVqEfiyfjRg1pgg34QaWaz?usp=drive_link)

## Transcrição

**[00:00]** Então, agora que a gente falou aqui sobre o Estado, eu quero falar sobre um ponto muito importante também no Terraform, que é o ciclo de vida. Porque quando eu crio uma infraestrutura, quando eu aplico aqui o meu projeto Terraform, eu tenho ali um ciclo de vida desse meu projeto. E, putz, um recurso meu, ele pode ser destruído, ele pode ser recriado, ele pode ser atualizado. E o Terraform, ele me dá ali algumas ferramentas, algumas funcionalidades para eu gerenciar esse ciclo de vida. Como, por exemplo, eu não quero que um recurso meu, que o meu cluster Kubernetes seja destruído. Porque eu estou em produção, porque eu estou em produção, porque eu estou em algum ambiente que não pode ser recriado.

**[00:53]** Eu quero ter um controle maior sobre o ciclo de vida dos meus recursos. Então é isso que a gente vai ver agora. Como prevenir destruições, como ver e como mexer com o ciclo de vida dos recursos e dos elementos do Terraforms.

---

← [Parametrização do Backend](../m10-estado-no-terraform/dp12-m10-a13-parametrizacao-do-backend.md) · [Create before destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a02-create-before-destroy.md) →
