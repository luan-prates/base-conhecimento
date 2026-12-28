---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Outras funcionalidades"
aula: 4
titulo: "Criando service para nossa app"
duracao: "08:28"
status: transcrita
conteudo_id: 7388
video_id: "878bbf37-a77b-42f5-8555-955467b947f4"
temas: []
---

# Criando service para nossa app

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Outras funcionalidades](f312-m04-outras-funcionalidades.md)

← [Trabalhando com templates](../m04-outras-funcionalidades/f312-m04-a03-trabalhando-com-templates.md) · [Configurando nginx como proxy reverso](../m04-outras-funcionalidades/f312-m04-a05-configurando-nginx-como-proxy-reverso.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente fez o nosso processo de cópia de um template, legal? Eu esqueci de falar uma coisa aqui pra você, tá? Se você entrar aqui nessa pasta e buscar por Jinja2, tá? Aqui ele vai dar um resumo aqui no próprio documentação do Ansible, como que você pode utilizar as variáveis e como é que tudo funciona aqui pra você, tá? Então, aqui é apenas uma documentação rápida pra você conseguir trabalhar com esses tipos de template e tudo mais. Lembrando também, tá? Jinja2 é um tipo de template padrão quando você está trabalhando com Python. Então, qualquer coisa que você buscar sobre isso, tá? Na hora que você estiver programando, utilizando, você pode googar tranquilamente porque existe todo um padrão, tá? Então, isso é super importante pra você saber porque todos os recursos que tem nesse template você vai conseguir aplicar. Tem condicionais, tem loops, etc, que você vai poder utilizar.

**[01:14]** Show de bola? Mas agora a gente vai fazer algo um pouquinho diferente, tá? Uma das coisas que seria muito interessante a gente fazer é, na hora que nós subirmos a nossa aplicação, ela já ser executada por padrão, tá? E como que eu posso fazer isso? Eu posso deixar ela rodando como executável, mas eu preciso, eu prefiro criar um tipo de um service, tá? Utilizando o systemd e etc, pra gente conseguir fazer isso, tá? Então, dentro dessa pasta files aqui, eu vou criar um app.service. Eu não sei se alguma vez você já criou um service dentro do seu servidor ou qualquer coisa desse tipo, mas basicamente eu vou colocar o seguinte, ó, service working directory é igual a barra app, legal? Eu vou pedir pra ele executar, né, o exec start, eu vou colocar um barra user, barra bin, barra node, index.js, eu vou colocar aqui um restart igual a always, restart aqui pra mim, vou também colocar aqui o standard, standard output, tá? Eu vou pedir pra ele mandar no syslog e eu vou colocar no standard, está difícil, hein? Standard error é igual também o syslog, eu vou colocar aqui o user, aqui a gente pode botar, eu vou colocar como root, tá?

**[02:57]** Mas o certo seria você rodar sempre como o Ubuntu, mas como aqui a gente já tá transformando, então a gente tem esse ponto. E eu vou dar um nome pra essa nossa app, tá? syslogidentifier é igual a app-node aqui pra mim, tá? Então fica mais legal essa syslogidentifier, legal? Se eu não cometi nenhuma gafe aqui de digitação, essa parada aqui em tese é pra funcionar, legal? Então o que que eu vou fazer agora aqui com isso? Eu vou simplesmente, eu vou copiar esse cara lá cima também, tá? Então vamos lá, eu vou chegar esse cara, copy app.service e eu vou colocar aqui então, copy, eu vou chamar app.service, que é o nome do meu arquivo, opa, src, né? app.service e o meu destino aqui, ele já até se tocou aqui, meu copilot, etc, systemd, system app.service, show de bola aqui pra mim.

**[04:21]** E agora, tá? Que eu tenho meu app.service, eu vou pedir pra ela iniciar, tá? Então eu vou colocar aqui, ó, enable app.service. Então agora aqui eu vou colocar, vou pedir pra subir como systemd mesmo, e eu vou colocar o nome da minha app, que é só app, né? E o enabled é yes, aqui pra mim. E o systemd aqui, né, Wesley? Vamos lá, vamos lá aqui pra gente. Então ele vai copiar esse arquivo, vai inicializar a nossa, o nosso serviço e vamos ver, tá? Se esse cara aqui está rodando. Para garantir que esse cara inicializou, eu também posso chegar e pedir para ele executar esse cara também, tá? Eu posso chegar e fazer o seguinte. Bom, vamos subir isso aqui primeiro, vamos lá. Vamos rodar, ele vai passar por todos aqueles passos, tudo bonitinho.

**[05:37]** Vamos lá, inicializando, criando diretório, copiando o package, rodando o npm, copiando o nosso app.service agora, copiou, enabled o serviço, tá? Então aqui quando ele deu o enable, só de eu ter copiado aqui, ele já deve ter rodado, mas eu acho que o app.service ainda não está rodando, tá? Então, pra fazer isso é simples. Basta eu colocar isso aqui na porta 3002, e se não tiver funcionando é porque não rodou, 3002. Aí ó, não está funcionando esse camarada. Então, o que eu vou fazer aqui pra gente? Eu vou também botar pra ele rodar o nosso serviço. Então, vou colocar name, run app.service e eu vou colocar agora aqui, o systemd, o name app, o service started. Vamos botar esse cara pra rodar.

**[06:46]** Vamos lá, instalando o nginx, copiando, fazendo todos os passos, e agora o passo diferente que ele vai dar vai ser o nosso run, né? O enable. Aí, esse enable significa pra na hora que esse cara inicializar a máquina pela primeira vez, ele vai inicializar a nossa aplicação. Esse cara bota a nossa aplicação pra rodar imediatamente, tá? Então, vamos ver se a nossa aplicação está rodando, mas por que que ela não rodou? Aqui, rodou. Então, o hello full cycle está funcionando. Então, a nossa aplicação aqui, Node.js, já está rodando tudo isso automatizado agora com o Ansible, legal? Porém, contudo, todavia, entretanto, o meu objetivo agora é a gente conseguir fazer o nginx acessar essa parada. Ou seja, quando eu acessar pela porta 80 no nginx, o nginx chamar essa minha aplicação, ou seja, o nginx está fazendo o papel de proxy reverso. E daí, se eu quisesse, eu poderia deixar só a porta 80, por exemplo, disponível e ninguém iria conseguir acessar essa porta 3002, tá? Só o nginx acessando internamente. E daí, eu teria minha aplicação web funcionando e tudo mais.

**[08:13]** Aí, se eu quisesse configurar certificado SSL, fazer coisas desse tipo, eu poderia trabalhar normalmente, eu teria uma aplicação com o nginx rodando. Legal? Então, vamos mexer com essa pegada do nginx aí no nosso próximo vídeo. Abração!

---

← [Trabalhando com templates](../m04-outras-funcionalidades/f312-m04-a03-trabalhando-com-templates.md) · [Configurando nginx como proxy reverso](../m04-outras-funcionalidades/f312-m04-a05-configurando-nginx-como-proxy-reverso.md) →
