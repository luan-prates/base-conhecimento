---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Outras funcionalidades"
aula: 1
titulo: "Criando app com express"
duracao: "04:41"
status: transcrita
conteudo_id: 7385
video_id: "ac9f770c-65dd-4485-a191-2410b0148fa2"
temas: []
---

# Criando app com express

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Outras funcionalidades](f312-m04-outras-funcionalidades.md)

← [Fazendo deploy da stack](../m03-trabalhando-com-playbooks/f312-m03-a09-fazendo-deploy-da-stack.md) · [Rodando npm remotamente](../m04-outras-funcionalidades/f312-m04-a02-rodando-npm-remotamente.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Nesse capítulo agora a gente vai explorar um pouquinho mais aquelas outras pastas que o Ansible Galaxy cria para a gente. A gente tem pastas de tudo quanto é jeito ali e eu queria utilizar um exemplo um pouquinho mais prático aqui para facilitar um pouco as nossas vidas e trazer um pouco mais de clareza para você. Maravilha? Então vamos nessa aqui agora para a tela do meu computador. Seguinte meu povo, vamos imaginar que a gente vai criar aqui uma aplicação simples. E eu não estou dizendo que é dessa forma que você faz deploy de aplicações com Ansible. O que eu estou querendo fazer aqui é criar apenas um exemplo para mostrar algumas funções, algumas coisas que você pode fazer utilizando aquela pasta. Então vamos imaginar o seguinte, que eu estou criando uma app e dentro dessa app a gente vai trabalhar com o Express, por exemplo, e fazer uma página de Olá Mundo. Mas além disso a gente quer trabalhar com o Endinex como proxy reverso ali na frente para a gente. Então o que acontece? Primeira coisa que eu vou fazer nesse momento aqui vai ser o seguinte, eu vou entrar nessa pasta app e eu vou dar aqui um npm init aqui para mim. Vou criar meu pack de app, tudo enter, tudo certinho aqui para mim e não tem

**[01:40]** erro nenhum aqui que eu vou fazer. Legal? Apenas criei um npm init e agora eu vou dar um npm install o Express aqui pra gente e ele vai instalar aqui o npm install. E outra coisa eu acho que agora ele dá um menos menos save automático. Deixa eu só dar uma olhada aqui. Ah, ele já dá um menos menos save automático. Maravilha. Então agora eu estou com o meu Express aqui, tudo bonitinho. O Express é instalado e agora eu vou criar um index.js aqui pra mim. Nesse index.js, simplesmente eu vou criar um Olá Mundo. Então eu vou colocar aqui const express é igual a require express, aqui eu vou colocar app, daí eu vou colocar o const port aqui pra gente, eu vou colocar uma porta 3000 no meu computador mesmo, depois se tiver em uso a gente troca. E aqui eu vou dar um app get e nesse app get a gente está dando um hello world, eu vou dar um hello full cycle aqui pra mim. Legal? E agora que a gente fez isso, um hello full cycle, agora eu vou dar um app.listen port e aqui pra mim está escutando a porta XPTO agora aqui pra mim. É muito fácil você trabalhar com o Copilot, ele vai digitando tudo aqui pra gente, mas maravilha, está feita aqui agora a minha aplicação. Se eu chegar agora aqui e dar um node index.js,

**[03:23]** ele vai falar que a minha porta provavelmente já está em uso, vamos trocar agora a minha porta pra 3002. Vamos lá, 3002 aqui, node index.js, está escutando a minha porta 3002, vou chegar aqui no meu navegador, localhost 2.3002 e está aqui, hello full cycle, deixa eu aumentar o zoom pra você. Então funcionou aqui a minha aplicação com o Express. Agora vamos imaginar que a gente quer fazer exatamente a mesma coisa utilizando agora o Ansible. Então como que a gente conseguiria fazer isso aqui no final das contas? Então vamos lá, primeira coisa eu poderia criar uma role que faz a instalação desses caras lá em cima, e na hora que ele faz essas instalações a gente vai ter essa aplicação rodando. Então esse é o primeiro ponto, a gente vai ter dois passos agora nesse momento. O primeiro passo vai ser a gente fazer o processo de instalação disso aqui com o Ansible, e depois o segundo passo vai ser a gente fazer o Nginx apontar para essa nossa aplicação com o show de bola. Então a gente continua aí no nosso próximo vídeo para fazer todo esse processo, vamos lá!

---

← [Fazendo deploy da stack](../m03-trabalhando-com-playbooks/f312-m03-a09-fazendo-deploy-da-stack.md) · [Rodando npm remotamente](../m04-outras-funcionalidades/f312-m04-a02-rodando-npm-remotamente.md) →
