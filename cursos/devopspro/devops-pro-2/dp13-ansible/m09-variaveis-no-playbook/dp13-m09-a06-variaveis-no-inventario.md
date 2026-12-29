---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Variáveis no Playbook"
aula: 6
titulo: "Variáveis no inventário"
duracao: "04:50"
status: transcrita
conteudo_id: 332
video_id: "fc4c6bea-a6c6-49f6-a14c-dca49cc7e34d"
temas: []
---

# Variáveis no inventário

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Variáveis no Playbook](dp13-m09-variaveis-no-playbook.md)

← [Linha de comando referenciando arquivos](../m09-variaveis-no-playbook/dp13-m09-a05-linha-de-comando-referenciando-arquivos.md) · [Introdução](../m10-registers/dp13-m10-a01-introducao.md) →

## Transcrição

**[00:00]** Agora eu vou te mostrar aqui a última forma de definir as variáveis que é utilizando o arquivo de inventário. Então para essa solução aqui eu vou trabalhar diferente. Eu não vou trabalhar utilizando só o local host aqui na minha máquina. Eu vou criar três máquinas na DigitalOcean. Na verdade eu já tenho criado aqui. O processo de criação da máquina virtual na digital você já sabe se você já acompanhou as outras aulas mas você pode utilizar qualquer máquina virtual que você tem acesso via SSH você sabe né então eu tenho aqui três máquinas com os ips públicos e eu vou fazer o seguinte eu vou vir aqui vou tirar aqui esse vars vou deletar esse cara é vou manter aqui o playbook eu só vou tirar aqui vou colocar um exibir mensagem só na uma apenas já que eu vou ter outras máquinas e tal e eu vou criar aqui o meu arquivo de inventário aqui eu vou criar um grupo chamado máquinas certo e vou colocar aqui também o máquinas vars para colocar aqui as variáveis especificar a chave que eu vou utilizar o usuário então vou já vou adicionar aqui inclusive vou colocar aqui ó ansible underscore ssh underscore private underscore keyfile certo? vou colocar aqui no caso eu já vou colocar a chave ssh que eu vou utilizar

**[01:40]** que vai ser a aula vou colocar também aqui o meu ansible underscore user no caso vai ser o root mesmo e aqui eu vou pegar os ips e colocar aqui então deixa eu colocar aqui o outro e aqui eu vou colocar o terceiro, certo? E agora, para especificar a variável, eu vou colocar onde? Vou colocar aqui no agrupamento de máquinas no vars. Então, mesma coisa, nome fulano, Vou botar aqui Fabrício, certo?

**[02:26]** Vou definir aqui as variáveis de todas essas máquinas. Então, agora, o que vai acontecer? Quando eu executar esse carinha, vai acontecer diferente. Eu vou botar aqui, ó, Ansible Playbook. Vou passar aqui o meu arquivo de rosto certo e vou executar aqui o playbook dessa forma executando assim opa nome is under fine deixa eu ver aqui o que que houve deixa eu ver aqui o meu arquivo r, arquivo nome, beleza, está salvo. Agora, por que que... Ah! Faz certo que dá certo, né?

**[03:12]** Opa! Tem que voltar lá no playbook e colocar aqui all, né? Eu não estou trabalhando mais local host. Faz certo que dá certo. Agora eu executo. Agora sim. Agora agora coloquei lá para ir apontar as máquinas a beleza faz certo que dá certo né então agora ele tá pegando direto lá do arquivo de inventário e eu posso fazer o seguinte eu coloquei aqui uma anotação onde eu defino as variáveis para todo o agrupamento de máquinas que foi definido aqui. Mas eu posso também colocar aqui um nome diferente, posso especificar uma máquina com a variável nome fulano.

**[04:09]** fulano e se eu executar aqui de novo ele vai colocar o Fabrício nas máquinas agrupadas e naquela máquina específica ele vai definir lá fulano ó fulano aqui tá no 51 beleza lá funcionou da maneira correta só presta atenção aí na hora de executar né para não cometer o mesmo erro que eu cometi aqui de não colocar o all no lugar do localhost. Se eu colocar aqui máquinas, também vai funcionar, que aí eu estou especificando o grupo aqui de máquinas, executo, vai ter o mesmo comportamento, não vai mudar em nada. Só cuidado para não botar o localhost. Ah, beleza beleza funcionou então dessa forma você também pode especificar suas variáveis direto no seu arquivo de inventário

---

← [Linha de comando referenciando arquivos](../m09-variaveis-no-playbook/dp13-m09-a05-linha-de-comando-referenciando-arquivos.md) · [Introdução](../m10-registers/dp13-m10-a01-introducao.md) →
