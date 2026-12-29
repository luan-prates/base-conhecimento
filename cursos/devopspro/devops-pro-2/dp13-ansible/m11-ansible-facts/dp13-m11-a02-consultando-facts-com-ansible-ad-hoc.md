---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Facts"
aula: 2
titulo: "Consultando facts com Ansible ad hoc"
duracao: "03:59"
status: transcrita
conteudo_id: 338
video_id: "7b348539-7e96-4847-b716-7fe7bf5e8563"
temas: []
---

# Consultando facts com Ansible ad hoc

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Facts](dp13-m11-ansible-facts.md)

← [Introdução](../m11-ansible-facts/dp13-m11-a01-introducao.md) · [Facts no Playbook](../m11-ansible-facts/dp13-m11-a03-facts-no-playbook.md) →

## Transcrição

**[00:00]** Então vamos lá, eu quero mostrar primeiro para você como está os facts das máquinas que foram executadas ali, que estão sendo gerenciadas pelo Ansible. Para fazer isso, você não precisa utilizar o seu playbook, você pode utilizar o comando fgerock mesmo, que você vai executar um comando pontual. um formato pontual existe um módulo para isso que é o módulo de setup que também faz parte do Ansible built-in e você pode utilizar esse cara sem problema nenhum quando você quiser saber ali um campo que você queira utilizar uma variável que seja coletada pelo getterfacts ok então a gente vai utilizar ele aqui eu tenho aqui três máquinas que estão rodando na DigitalOcean.

**[00:45]** Se eu abrir o VS Code, eu tenho aqui também o meu arquivo de inventário com todas as três máquinas. E a gente vai utilizar esse cenário. Você pode utilizar esse cenário, você pode ter máquinas virtuais, não tem problema nenhum. E para listar todas as variáveis coletadas pelo Fax, eu executo o ansible, vou pegar de todas as máquinas, vou passar aqui o inventário, o arquivo de inventário, que vai ser o host, e aqui eu vou especificar o módulo que vai ser o setup. Executo esse cara, vamos ver aqui o resultado, e demora um pouquinho que ele tá pegando ali todos os valores executou aqui ele me retorna aqui ó uma porrada de variáveis que eu posso utilizar eu posso por exemplo executar aqui para saber uma específica é eu deixo botar aqui posso utilizar aqui por exemplo grep né para verificar aqui.

**[01:47]** Então, vou pegar aqui o Ansible ETH. Vamos ver se vai funcionar. Executo aqui. Vamos ver aqui o retorno. Olha lá. Ele me retorna aqui todos os Ansible ETH, que são os adaptadores de rede. Aí eu tenho o 0 e o 1 em cada um deles. Tenho aqui, no caso, 6 adaptadores. Faz sentido. 3 máquinas. um IP público, um IP interno da nuvem, então cada máquina vai ter realmente 2 adaptadores. Mas aqui você vê que o objeto já é complexo, está entre chaves, eu tenho aqui outros campos que também vão fazer parte. Então filtrar com o grep não vai ser interessante aqui no caso do setup mas como ele é um módulo eu posso verificar na documentação e ver aqui o que que eu posso utilizar inclusive eu tenho aqui ó o filter para filtrar eu vou colocar o link desse modo aí embaixo na plataforma para você ver melhor mas eu vou tirar então aqui o grep e vou passar aqui ó, "-a", vou passar o filter e vou utilizar aqui o ansible underscore eth, no caso vou botar aqui asterisco, eu quero pegar todos e fecho aspas e executo de novo ele vai estar aqui todos os adaptadores de rede e todas as informações todos os dadosadores de rede todas as informações todos os dados referentes a cada um deles aqui no caso você vê que já é grande que eu tenho porrada de informações que eu posso utilizar no getterfax e aqui ó aqui é de uma máquina se eu subir aqui eu tenho de outra máquina certo e aqui eu tenho cada informação do meu adaptador de rede está ativo qual é o device as features que estão habilitadas eu tenho aqui o

**[03:31]** ipv4 que é o meu endereço tem aqui o ipv6 tem aqui todas as informações e aqui também ó no segundo adaptador de rede beleza então dessa forma você consegue verificar todos os facts disponíveis e você pode filtrar também certo então vamos dar uma olhada agora como é que eu faço pra visualizar essas informações no playbook direto no meu playbook

---

← [Introdução](../m11-ansible-facts/dp13-m11-a01-introducao.md) · [Facts no Playbook](../m11-ansible-facts/dp13-m11-a03-facts-no-playbook.md) →
