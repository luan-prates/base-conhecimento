---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Trabalhando com Playbooks"
aula: 6
titulo: "Instalando docker compose"
duracao: "07:02"
status: transcrita
conteudo_id: 7381
video_id: "f88469df-2138-4e03-aa14-f1ca6c0acdfb"
temas: []
---

# Instalando docker compose

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Trabalhando com Playbooks](f312-m03-trabalhando-com-playbooks.md)

← [Instalando docker usando ansible role](../m03-trabalhando-com-playbooks/f312-m03-a05-instalando-docker-usando-ansible-role.md) · [Inicializando docker swarm](../m03-trabalhando-com-playbooks/f312-m03-a07-inicializando-docker-swarm.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? No nosso vídeo anterior o que a gente acabou fazendo no final das contas? Nós instalamos o docker, rodamos o docker na uma das máquinas que a gente subiu e agora o que nós vamos fazer? Nós vamos instalar o docker compose. O docker compose não vem de graça olha só vou chegar aqui na minha máquina docker compose e você vai ver aqui que ele deu um comando not found. A gente tem uma opção aqui de dar um apt-get install o docker compose. Quando a gente dá um apt-get install docker compose aqui pra gente nós temos duas opções uma opção é trabalhar dessa forma a outra opção no final das contas é instalar o docker compose através do python. É isso mesmo o docker compose ele é feito em python então ele precisa do python 3, ele precisa do pip para fazer a instalação, ele precisa de um pacote para conseguir parciar json, então ele precisa de bastante coisa aqui pra gente trabalhar Então o que eu resolvi fazer? Ao invés de a gente instalar o docker compose com apt e etc por que não a gente não pode brincar e fazer esse processo de instalação utilizando o python aí de forma geral. Mas aí que está o grande ponto quando a gente vai fazer isso trabalhando com python a gente precisa de alguns outros pacotes aqui pra mim. Então eu vou fazer o seguinte eu vou colocar aqui um name install a docker compose dependences

**[01:45]** e aqui eu vou fazer o seguinte eu vou colocar o meu apt dentro do apt eu vou colocar o name dentro do name eu vou colocar aqui quais são os caras que eu vou trabalhar. Nesse caso eu vou colocar o python 3 pip, vou colocar o virtualenv também que normalmente é padrão, virtualenv, vou colocar aqui também o python 3 setuptools que normalmente é utilizado. Então a gente tem o python 3, bom eu acho que está de boa aqui com que a gente está trabalhando aqui eu vou colocar state present e eu vou colocar aqui update cache yes aqui para mim. Maravilha agora que eu tenho esse cara que acabando de instalar esse cara eu posso fazer o que? Eu posso fazer o processo de instalação do meu docker compose aqui. Uma das coisas que eu vou ter que fazer aqui então vai ser o seguinte eu vou fazer aqui o name eu vou colocar install o docker module for python. O python ele precisa de um módulo para a gente fazer o processo de instalação então aqui eu vou fazer a instalação desse módulo aqui pra gente. Uma outra coisa que eu vou fazer aqui também é install um pacote chamado jsondiff que nos ajuda a fazer o nosso querido jsondiff. Eu vou deixar aqui como

**[03:31]** present e aqui eu vou deixar esse aqui como present pra gente conseguir trabalhar e agora se eu quiser trabalhar aqui eu vou mandar ele instalar o nosso docker compose. Então de uma forma ou de outra eu prefiro ter essas dependências aqui do que necessariamente dando um apt direto no meu docker compose. Eu posso chegar simplesmente aqui apt name docker compose present e eu tô feliz agora aqui. Então essa é uma forma aqui. Wesley como que você sabe que daria as formas de instalar o docker compose? Se eu chegar aqui no meu ubuntu e dar um apt install docker compose vamos ver o que que ele retorna aqui pra mim. Ah, eu tenho que dar um sudo sudo né?

**[04:22]** Vamos lá apt install docker compose ele iria instalar tudo aqui pra mim e vamos ver docker compose aqui funcionando o meu docker compose. Então o que acontece? Se você olhar grande parte desses caras que eu estava instalando como dependência o que ele vai fazer? Ele vai ajudar pra eu fazer o processo de instalação do docker compose. Como a gente está trabalhando com o apt de forma geral o apt ele já pega as sub-dependências. Então o que a gente pode fazer? A gente pode ou rodar esse cara direto ou rodar o docker compose a partir do pip também pra fazer a instalação.

**[05:17]** Obviamente eu prefiro fazer a partir do apt por um único motivo. O motivo é claro, o apt ele pega tudo com outras dependências para conseguir nos ajudar. Então vamos fazer o seguinte, eu simplesmente posso mandar esse cara pra cá, posso ver se eu instalei mais algum cara do python também não vou precisar porque ele vai instalar essas dependências aqui pra mim e vamos ver se vai rolar dessa forma agora aqui. Então o que eu vou fazer? Eu vou sair da minha máquina e vou rodar o meu playbook. Lembrando que uma máquina já está com o docker compose. Então vamos ver como é que ele vai se comportar agora aqui nesse momento. Legal? Então vamos lá, instala o docker agora aqui, instala o docker compose. Uma ele já deu ok. Por que uma ele já deu ok? Porque a gente instalou manualmente e ele consegue perceber que a gente instalou manualmente. As outras duas ele instalou através aqui do meu encebo.

**[06:26]** Então isso aqui era somente pra você ver como que a gente pode trabalhar adicionando, rodando outros pacotes, instalando o python, instalando outros caras pra gente conseguir trabalhar. Mas de uma forma ou de outra eu sempre recomendo você trabalhar com apt, mas ao mesmo tempo a gente tem que lembrar que o apt no final das contas ele pega uma árvore de dependências pra você trabalhar e você pode baixar essas dependências principalmente no caso do python utilizando pip ou qualquer coisa desse tipo. Maravilha? Um grande abraço pra você, tudo de bom e até o nosso próximo vídeo.

---

← [Instalando docker usando ansible role](../m03-trabalhando-com-playbooks/f312-m03-a05-instalando-docker-usando-ansible-role.md) · [Inicializando docker swarm](../m03-trabalhando-com-playbooks/f312-m03-a07-inicializando-docker-swarm.md) →
