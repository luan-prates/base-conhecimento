---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Variables"
aula: 6
titulo: "Map"
duracao: "03:20"
status: transcrita
conteudo_id: 250
video_id: "3e35f39f-219a-4804-9c03-c258ce5a70c7"
temas: []
---

# Map

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Variables](dp12-m03-variables.md)

← [List](../m03-variables/dp12-m03-a05-list.md) · [Set](../m03-variables/dp12-m03-a07-set.md) →

## Transcrição

**[00:00]** Agora eu quero te mostrar o tipo map. O tipo map funciona igual a um dicionário. Você vai colocar uma chave e vai declarar um valor. Mas aí a estrutura é diferente. Não é assim nesse formato de array. Você vai abrir chaves aqui e vai colocar, no caso aqui, a string. Eu vou colocar três tipos de máquinas, três perfis de máquinas diferentes. Vou botar aqui máquina pequena né como se eu tivesse simulando ali três tipos diferentes de setup de máquina para colocar no meu projeto terraform e aí eu coloco aqui ó pequena digitalocean s1vcpu aqui no caso 2 gigabytes certo aí aqui eu coloco aqui embaixo deixou acertar aqui outros valores bota pequeno aqui média e aqui no caso grande e aqui no caso vou mudar vou botar aqui dois aqui no caso quatro aqui quatro e aqui oito gigas de ram e aí eu declaro esses perfis de máquinas que eu posso utilizar no projeto aqui no caso né novamente esse map vai funcionar porque eu não estou declarando o tipo nenhum e deixou só pegar esse valor aqui deixa eu ver que não terraforme tf vars vou colocar aqui também tá deixou pegar esse valor aqui colocar dessa forma perto poderia mudar

**[01:40]** aqui mas não vou fazer você Você já pegou essa manha. Deixa eu botar aqui, terraform apply. Deixa eu pegar aqui. Ah, não mudei lá no meu arquivo main. No caso aqui, eu vou mudar. Não estou pegando mais aqui o índice. Vou pegar aqui a chave do valor que eu vou utilizar. No caso aqui, eu vou botar a máquina pequ do valor que eu vou utilizar no caso aqui eu vou botar a máquina pequena coloco aqui ok, pequena volto aqui, aplico beleza, olha lá, ele vai forçar aqui a troca ok, vamos voltar lá no arquivo tá lá, olha, qual que eu escolhi, no caso foi o pequeno posso botar o, op opa posso botar aqui o média também né média e aí executa aqui o apply yes novamente veja aqui o arquivo lá mudou e para deixar claro aqui o valor que eu vou utilizar o melhor tipo que eu vou usar aqui eu posso botar aqui string e aí ele vai funcionar numa boa agora se eu colocar aqui também number eu poderia utilizar não tem problema nenhum ele já vai dar problema falando olha você tá passando o string onde na verdade eu quero um valor numérico não faça isso então o string ele diferente do list ele funciona como um dicionário onde eu vou colocar a chave e vou pegar ali depois o valor para declarar ali o que que eu vou utilizar

---

← [List](../m03-variables/dp12-m03-a05-list.md) · [Set](../m03-variables/dp12-m03-a07-set.md) →
