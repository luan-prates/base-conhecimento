---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Registers"
aula: 2
titulo: "Register Hands On"
duracao: "05:31"
status: transcrita
conteudo_id: 334
video_id: "a8bfd592-681a-4081-a852-c68380f9544a"
temas: []
---

# Register Hands On

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Registers](dp13-m10-registers.md)

← [Introdução](../m10-registers/dp13-m10-a01-introducao.md) · [Exemplo Prático](../m10-registers/dp13-m10-a03-exemplo-pratico.md) →

## Transcrição

**[00:00]** Então vamos lá, eu continuo aqui com as minhas três máquinas virtuais que eu estava utilizando antes. Se você não viu aí o vídeo anterior, ou você assiste e faz as máquinas virtuais, mas crie aqui três máquinas virtuais, você pode utilizar a DigitalOcean, seu ambiente virtualizado, não tem problema nenhum. E aqui eu vou fazer o seguinte, eu vou abrir o VS Code, vou mudar aqui o meu playbook do exercício anterior, certo? E eu vou utilizar aqui essa estrutura especificando o name, resultado de um comando. Vou especificar aqui os hosts colocando all.

**[00:45]** No caso aqui eu vou utilizar os mesmos hosts. Na verdade eu vou deletar aqui a variável anterior. Vou colocar aqui as minhas tasks. E nas minhas tasks eu vou especificar um primeiro que vai ser a execução de um comando certo no caso aqui eu vou utilizar o ansible.builtin.shell que é a execução de um comando shell no caso eu vou colocar aqui um ps eu quero ver os processos que estão sendo executados aqui na máquina e aqui o que que eu vou fazer eu vou verificar né o resultado desse comando e aí eu vou falar olha eu quero registrar na o resultado desse comando em uma variável. E aí eu vou botar aqui um psresult, dessa forma aqui.

**[01:49]** E aí, o que o Ansible vai fazer? Ele vai executar o comando, aqui o comando ps, e vai pegar o output e registrar nessa variável psresult. Então, toda vez que você quiser pegar o resultado da execução de um módulo, você vai utilizar aqui o register. E para a gente ver aqui o resultado, eu coloco aqui, né, o nosso já conhecido debug. Coloca aqui name e aí, encebo a copiar aqui né poderia até nem colocar né já queria do built in mas vou colocar certo vou botar aqui debug certo e aí eu vou botar aqui a mensagem lembrando que eu vou trabalhar com um template então, chaves duplas coloco aqui, dessa forma ele vai imprimir o resultado pra mim no terminal então eu venho agora em sableplaybook menos i host playbook, executo vamos ver o que ele vai fazer aí pegou o valor e aqui, cada um deles né, aqui deu ok e ele me mostra aqui o valor mas você vê que ele me mostra vários parâmetros ele tem vários campos aqui e o stdout que é justamente o output e o legal aqui que ele tem também o stdoutlines onde ele me mostra a linha e executada que o output só que com as linhas aqui separadamente me dá ó linha a linha

**[03:35]** do resultado então você pode tratar aqui a string inteira ou você pode tratar aqui, linha a linha. Tem outros dados aqui também, ele me mostra o Changed, que mudou o estado com essa execução. Aqui o comando que foi executado, aqui o momento em que foi executado, se falhou, se não falhou. Então, esses valores você pode utilizar futuramente e a gente vai utilizar daqui a pouquinho. Então é importante que você saiba como pegar uma variável utilizando o register, certo? E aqui ele vai me mostrar de cada um deles, porque a gente sabe que dependendo do comando que você vai executar, pode ser diferente dependendo da máquina, do setup anterior que ele teve e por aí vai.

**[04:26]** Ele me mostra todos os processos em execução. Se eu quiser pegar só o STD out, não tem problema. O que eu vou fazer? Eu vou alterar aqui e boto o campo específico. O STD, deixa eu pegar aqui, como é que é? STD out deixa eu pegar aqui, como é que é? STD out, certo? Se eu colocar aqui dessa forma, ele vai executar de novo e aí não vai pegar todos os valores. Ele vai pegar só lá o STD out. Aí pegou aqui os valores do servidor, a gente vai ver isso mais pra frente. Ele mostra aqui o changes, né? Porque eu executei o comando, e aqui, ó, a mensagem, ele me mostra só o output do comando, então você pode coletar a variável e trabalhar ali com os campos que você quiser, beleza?

**[05:18]** Bom, então agora a gente vai fazer outros exemplos aqui na prática, eu vou, por exemplo, agora, reaproveitar, né, a criação de usuário, só que de uma forma muito mais otimizada. Vamos ver no próximo vídeo.

---

← [Introdução](../m10-registers/dp13-m10-a01-introducao.md) · [Exemplo Prático](../m10-registers/dp13-m10-a03-exemplo-pratico.md) →
